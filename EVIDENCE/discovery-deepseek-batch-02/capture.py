"""Count a child at successful Popen and preserve its raw streams on the first stop."""
from contextlib import contextmanager
import os
import selectors
import signal
import subprocess
import time


@contextmanager
def finish_start_receipt():
    # The child inherits normal signal masks. Defer Python handlers across Popen and its durable start receipt.
    signals = (signal.SIGINT, signal.SIGHUP, signal.SIGTERM, signal.SIGALRM)
    handlers = {sig: signal.getsignal(sig) for sig in signals if callable(signal.getsignal(sig))}
    pending = []
    def remember(signum, frame):
        if not pending:
            pending.append((signum, frame))
    try:
        for sig in handlers:
            signal.signal(sig, remember)
        yield
    finally:
        for sig, handler in handlers.items():
            signal.signal(sig, handler)
        if pending:
            sig, frame = pending[0]
            handlers[sig](sig, frame)


def stop_reason(exc):
    if isinstance(exc, TimeoutError) or isinstance(exc, subprocess.TimeoutExpired):
        return "case wall clock expired"
    return type(exc).__name__


def capture(argv, child, work, output, receipt, *, save, now, stop_type, seconds, on_started):
    deadline = time.monotonic() + seconds
    stop = None
    pending, stderr_tail = b"", b""
    with (output / "stdout.jsonl").open("xb", buffering=0) as raw, (output / "stderr.log").open("xb", buffering=0) as errors:
        process = None
        files = {}
        try:
            with finish_start_receipt():
                process = subprocess.Popen(argv, cwd=work, env=child, stdin=subprocess.DEVNULL,
                                           stdout=subprocess.PIPE, stderr=subprocess.PIPE, start_new_session=True)
                files = {process.stdout: raw, process.stderr: errors}
                start = {"pid": process.pid, "session_id": receipt.session, "utc": now()}
                try:
                    save(output / "process-start.json", start)
                finally:
                    on_started(start)
            with selectors.DefaultSelector() as watcher:
                for stream in files:
                    watcher.register(stream, selectors.EVENT_READ)
                while watcher.get_map():
                    remaining = deadline - time.monotonic()
                    if remaining <= 0:
                        raise TimeoutError()
                    ready = watcher.select(remaining)
                    for key, _ in ready:
                        stream = key.fileobj
                        data = os.read(stream.fileno(), 65536)
                        if not data:
                            watcher.unregister(stream)
                            if stream is process.stdout and pending.strip():
                                receipt.observe(pending)
                            continue
                        files[stream].write(data)
                        if stream is process.stderr:
                            tail = stderr_tail + data.lower()
                            stderr_tail = tail[-256:]
                            if any(msg in tail for msg in (b"invalid api key", b"authentication required", b"do you trust",
                                                           b"permission denied", b"insufficient quota", b"rate limit exceeded")):
                                raise stop_type("authentication, trust, permission or quota error on stderr")
                            continue
                        pending += data
                        while b"\n" in pending:
                            line, pending = pending.split(b"\n", 1)
                            if line.strip():
                                receipt.observe(line)
                        if receipt.terminal:
                            deadline = min(deadline, time.monotonic() + 3)
            code = process.wait(timeout=max(0, deadline - time.monotonic()))
            if code != 0 or not receipt.terminal:
                raise stop_type("nonzero exit or missing terminal receipt")
        except (Exception, KeyboardInterrupt) as exc:
            if process is None:
                raise
            stop = str(exc) if isinstance(exc, stop_type) else stop_reason(exc)
        finally:
            if process is not None:
                # The leader can exit 0 while another member of this case's group continues mutating the fixture.
                try:
                    os.killpg(process.pid, signal.SIGKILL)
                except ProcessLookupError:
                    pass
                process.wait()
                for stream, destination in files.items():
                    try:
                        os.set_blocking(stream.fileno(), False)
                        while True:
                            data = os.read(stream.fileno(), 65536)
                            if not data:
                                break
                            destination.write(data)
                    except BlockingIOError:
                        pass
                    finally:
                        stream.close()
                save(output / "process-exit.json", {"pid": process.pid, "session_id": receipt.session, "utc": now(),
                                                   "exit_code": process.returncode, "stop": stop, "receipt": receipt.summary()})
        return process.returncode, stop
