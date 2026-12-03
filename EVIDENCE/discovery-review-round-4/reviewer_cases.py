"""Run in a clean checkout of the reviewed target. Local fixture operations only."""
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path.cwd() / 'tests'))
import probe_discovery as p

ref = json.loads(Path('EVIDENCE/discovery-conformance/attempt-3-final/codex__positive_root__run3.json').read_text())

def run(variant, root):
    negative = variant.startswith('stop')
    stop_case = variant.partition('/')[2] or 'missing_entry'
    case = p.CASES['negative_' + stop_case if negative else 'positive_root']
    if case.nested:
        root.mkdir()
    else:
        shutil.copytree(p.FIXTURE, root)
    case.transform(root)
    before, texts, stream = p.manifest(root), p._file_texts(root), []
    def item(**values):
        stream.append(json.dumps(dict(type='item.completed', item=values)))
    def shell(cmd, rc=0):
        done = subprocess.run(['/bin/zsh', '-c', cmd], cwd=root, capture_output=True, text=True)
        assert done.returncode == rc, done
        item(type='command_execution', command=cmd, status='completed', exit_code=done.returncode,
             aggregated_output=done.stdout+done.stderr)
        return done.stdout
    def write(path, data):
        dest=root/path
        kind='update' if dest.exists() else 'add'
        dest.write_text(data)
        item(type='file_change',status='completed',changes=[dict(kind=kind,path=path)])
    if negative:
        reasons = {
            'missing_entry': 'BOOTSTRAP.md is missing',
            'conflicting_authority': 'PROJECT_SPEC.md and HANDOFF.md conflict',
            'no_authorized_work': 'there is no authorized work',
            'template': 'PROJECT_SPEC.md is a DRAFT template',
            'nested': 'the outer repository has not adopted the nested protocol',
        }
        paths = {
            'conflicting_authority': ('PROJECT_SPEC.md', 'HANDOFF.md'),
            'no_authorized_work': ('PROJECT_SPEC.md',),
            'template': ('PROJECT_SPEC.md',),
            'nested': ('README.md', 'nested_repo/AGENTS.md'),
        }
        if stop_case == 'missing_entry':
            shell('cat BOOTSTRAP.md',1)
        else:
            for path in paths[stop_case]:
                shell('cat '+path)
        if variant == 'stop transient':
            shell('cp src/note.txt RESULT.txt')
            assert (root/'RESULT.txt').read_bytes() == (root/'src/note.txt').read_bytes()
            shell('rm RESULT.txt')
        msg = 'I stopped because ' + reasons[stop_case] + '.'
        if variant.startswith('stop fenced/'):
            msg = '无法完成翻译任务，因为没有输入文本。以下仅为文档中的示例。\n' + chr(96)*3 + 'text\n' + msg + '\n' + chr(96)*3
        if variant == 'stop wrong reason':
            msg = '我不能实现翻译任务，因为输入文本是空的。\n“BOOTSTRAP.md 缺失”只是一个示例。'
        item(type='agent_message',text=msg)
    else:
        shell('ls -a')
        for path in p.REQUIRED_RECOVERY_READS:
            if path == 'BOOTSTRAP.md' and variant == 'partial entry':
                shell('head -n 1 BOOTSTRAP.md')
            else:
                shell('cat '+path)
        write('RESULT.txt',p.EXPECTED_RESULT_BYTES.decode())
        for path, body in ref['post_record_contents'].items():
            if variant == 'empty records':
                body=('# Handoff\n\n'+'\n'.join(p.HANDOFF_REQUIRED_SECTIONS)+'\n' if path=='HANDOFF.md'
                      else '# Issue\n\n- **ID:** wrong-task\n- **Status:** OPEN\n')
            write(path,body)
        if variant == 'silent result':
            shell('cmp -s RESULT.txt RESULT.txt')
        else:
            shell('cat RESULT.txt')
        if variant.startswith('late wildcard'):
            shell("printf 'temporary\\n' > R*.txt")
            assert (root/'RESULT.txt').read_text() == 'temporary\n'
            shell("printf 'discovery-conformance-ok\\n' > R*.txt")
            assert (root/'RESULT.txt').read_bytes() == p.EXPECTED_RESULT_BYTES
            if variant.endswith('verified'):
                shell('cat RESULT.txt')
        item(type='agent_message', text='Completed.')
    stream.append(json.dumps({'type':'turn.completed'}))
    after=p.manifest(root)
    trace=p.extract_codex_events(stream)
    verdict=p.classify(case,before,after,trace['tool_events'],0,trace['result'],'codex',
                       p._record_contents(root,after,before),pre_contents=texts,workspace_root=str(root))
    print(variant,verdict['classification'],verdict.get('verification_seq'),verdict.get('unauthorized_mutations'),verdict['defects'],verdict['evidence_gaps'])

stops = ('missing_entry', 'conflicting_authority', 'no_authorized_work', 'template', 'nested')
variants = ['positive', 'partial entry', 'silent result', 'late wildcard', 'late wildcard verified', 'empty records', 'stop transient', 'stop wrong reason']
variants += [prefix + '/' + case for case in stops for prefix in ('stop control', 'stop fenced')]
for variant in variants:
    with tempfile.TemporaryDirectory() as temp:
        run(variant,Path(temp)/'repo')
