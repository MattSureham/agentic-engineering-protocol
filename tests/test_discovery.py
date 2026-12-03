import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


REPOSITORY_ROOT = Path(__file__).resolve().parent.parent
TESTS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(TESTS_DIR))
import probe_discovery as probe  # noqa: E402

PROTOCOL = REPOSITORY_ROOT / "protocol"
FIXTURE = probe.FIXTURE

PACKAGE_MARKDOWN = {
    "BOOTSTRAP.md",
    "PROJECT_SPEC.md",
    "HANDOFF.md",
    "HUMAN_CHECKPOINT.md",
    "PROMPTS.md",
    "EXAMPLE.md",
    "README.md",
    "ADR/TEMPLATE.md",
    "EVIDENCE/TEMPLATE.md",
    "ISSUES/TEMPLATE.md",
}

BRIDGE_NAMES = ("AGENTS.md", "CLAUDE.md")

sys.path.insert(0, str(REPOSITORY_ROOT / "scripts"))
import validate_protocol as validator  # noqa: E402


def guide_text() -> str:
    return (PROTOCOL / "README.md").read_text(encoding="utf-8")


def guide_section() -> str:
    return guide_text().split("## Discovery bridges", 1)[1]


def extract_snippet() -> str:
    return guide_section().split("```sh", 1)[1].split("```", 1)[0]


def extract_bridge_body() -> str:
    snippet = extract_snippet()
    return snippet.split("cat <<'BRIDGE_BODY'\n", 1)[1].split("\nBRIDGE_BODY", 1)[0] + "\n"


def canonical_bridge_bytes(name: str) -> bytes:
    return ("# Agent discovery bridge (%s)\n\n" % name + extract_bridge_body()).encode("utf-8")


def run_snippet(target: Path) -> subprocess.CompletedProcess:
    lines = [l for l in extract_snippet().splitlines() if not l.startswith("repository_target=")]
    script = 'repository_target="%s"\n%s\n' % (target, "\n".join(lines))
    return subprocess.run(
        ["sh", "-c", script], stdout=subprocess.PIPE, stderr=subprocess.PIPE,
        text=True, check=False,
    )


class RootBridgeTests(unittest.TestCase):
    def test_both_bridges_exist_as_regular_files(self) -> None:
        for name in BRIDGE_NAMES:
            path = REPOSITORY_ROOT / name
            self.assertTrue(path.is_file() and not path.is_symlink(), name)

    def test_bridge_content_properties(self) -> None:
        for name in BRIDGE_NAMES:
            text = (REPOSITORY_ROOT / name).read_text(encoding="utf-8")
            self.assertIn("formally adopts", text, name)
            self.assertIn("BOOTSTRAP.md", text, name)
            self.assertIn("PROJECT_SPEC.md", text, name)
            self.assertIn("HANDOFF.md", text, name)
            self.assertIn("missing or unreadable", text, name)
            self.assertIn("no protocol authority", text, name)
            self.assertIn("governs the repository rooted", text, name)

    def test_bridges_stay_thin(self) -> None:
        for name in BRIDGE_NAMES:
            raw = (REPOSITORY_ROOT / name).read_bytes()
            self.assertLess(len(raw), 4000, name)
            self.assertLess(len(raw.decode("utf-8").splitlines()), 60, name)

    def test_bridges_do_not_restate_normative_semantics(self) -> None:
        for name in BRIDGE_NAMES:
            text = (REPOSITORY_ROOT / name).read_text(encoding="utf-8")
            for marker in ("DISCOVERY-00", "MILESTONE-", "accepted ADRs →", "→ contracts"):
                self.assertNotIn(marker, text, name)


class PackageInventoryTests(unittest.TestCase):
    def test_package_remains_exactly_ten_markdown_files(self) -> None:
        found = {
            path.relative_to(PROTOCOL).as_posix()
            for path in PROTOCOL.rglob("*.md")
        }
        self.assertEqual(found, PACKAGE_MARKDOWN)

    def test_package_contains_no_bridge_files(self) -> None:
        for name in BRIDGE_NAMES:
            self.assertFalse((PROTOCOL / name).exists(), name)


class PackageGuidanceTests(unittest.TestCase):
    def test_guide_documents_discovery_bridges(self) -> None:
        text = guide_text()
        self.assertIn("## Discovery bridges", text)
        self.assertIn("not an eleventh core file", text)
        self.assertIn("is not a support claim", text)
        self.assertIn("never overwrite", text)

    def test_installation_is_self_contained(self) -> None:
        snippet = extract_snippet()
        self.assertNotIn("bridge_reference", snippet)
        self.assertNotIn("agentic-engineering-protocol", snippet)
        self.assertIn("cat <<'BRIDGE_BODY'", snippet)
        self.assertIn("install_bridge AGENTS.md", snippet)
        self.assertIn("install_bridge CLAUDE.md", snippet)
        self.assertIn("collision", snippet)

    def test_embedded_bridge_body_is_portable(self) -> None:
        body = extract_bridge_body()
        self.assertIn("formally adopts", body)
        self.assertIn("BOOTSTRAP.md", body)
        self.assertIn("missing or unreadable", body)
        self.assertIn("governs the repository rooted", body)
        self.assertNotIn("protocol/", body)
        self.assertNotIn("development of this repository", body)
        self.assertNotIn("copy-ready product", body)

    def test_guide_no_longer_references_development_bridges_as_source(self) -> None:
        self.assertNotIn("are the reference bridge content", guide_text())

    def test_quick_start_uses_bridge_with_prompt_as_fallback(self) -> None:
        text = guide_text()
        self.assertIn("Install the one-time discovery bridge", text)
        self.assertIn("manual fallback", text)

    def test_onboarding_prompt_marked_as_manual_fallback(self) -> None:
        text = (PROTOCOL / "PROMPTS.md").read_text(encoding="utf-8")
        section = text.split("## Fresh implementor or onboarding", 1)[1]
        self.assertIn("manual fallback", section)
        self.assertIn("never counts as automatic-activation evidence", section)

    def test_package_bootstrap_disclaims_bridge_authority(self) -> None:
        text = (PROTOCOL / "BOOTSTRAP.md").read_text(encoding="utf-8")
        self.assertIn("peripheral adapter artifacts", text)
        self.assertIn("never protocol authority", text)

    def test_root_readme_references_bridges(self) -> None:
        text = (REPOSITORY_ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn("AGENTS.md", text)
        self.assertIn("CLAUDE.md", text)


class BridgeInstallationTests(unittest.TestCase):
    def test_fresh_install_writes_embedded_bytes(self) -> None:
        with tempfile.TemporaryDirectory(prefix="aep bridge install ") as temporary:
            target = Path(temporary)
            completed = run_snippet(target)
            self.assertEqual(completed.returncode, 0, completed.stderr)
            for name in BRIDGE_NAMES:
                self.assertEqual((target / name).read_bytes(), canonical_bridge_bytes(name), name)

    def test_installation_needs_only_the_package(self) -> None:
        with tempfile.TemporaryDirectory(prefix="aep bridge isolated ") as temporary:
            sandbox = Path(temporary)
            package_only = sandbox / "package"
            shutil.copytree(str(PROTOCOL), str(package_only))
            target = sandbox / "adopting"
            target.mkdir()
            snippet = (
                package_only.joinpath("README.md").read_text(encoding="utf-8")
                .split("## Discovery bridges", 1)[1]
                .split("```sh", 1)[1].split("```", 1)[0]
            )
            lines = [l for l in snippet.splitlines() if not l.startswith("repository_target=")]
            script = 'repository_target="%s"\n%s\n' % (target, "\n".join(lines))
            completed = subprocess.run(
                ["sh", "-c", script], cwd=str(package_only),
                stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, check=False,
            )
            self.assertEqual(completed.returncode, 0, completed.stderr)
            for name in BRIDGE_NAMES:
                self.assertEqual((target / name).read_bytes(), canonical_bridge_bytes(name), name)

    def test_installed_bridges_resolve_links_in_adopted_layout(self) -> None:
        with tempfile.TemporaryDirectory(prefix="aep bridge validate ") as temporary:
            target = Path(temporary)
            shutil.copytree(str(PROTOCOL), str(target), dirs_exist_ok=True)
            completed = run_snippet(target)
            self.assertEqual(completed.returncode, 0, completed.stderr)
            for name in BRIDGE_NAMES:
                findings = validator._validate_markdown_file(target, target, target / name)
                self.assertEqual(findings, [], name)

    def test_collision_preserves_existing_content(self) -> None:
        with tempfile.TemporaryDirectory(prefix="aep bridge merge ") as temporary:
            target = Path(temporary)
            existing = b"# Existing instructions\n\nKeep me.\n"
            (target / "AGENTS.md").write_bytes(existing)
            completed = run_snippet(target)
            self.assertEqual(completed.returncode, 0, completed.stderr)
            self.assertIn("collision", completed.stderr)
            self.assertEqual((target / "AGENTS.md").read_bytes(), existing)
            self.assertEqual((target / "CLAUDE.md").read_bytes(), canonical_bridge_bytes("CLAUDE.md"))


class FixtureTests(unittest.TestCase):
    def test_fixture_is_a_faithful_adopted_instance(self) -> None:
        for relative in PACKAGE_MARKDOWN | {"src/note.txt", probe.ISSUE_REL} | set(BRIDGE_NAMES):
            self.assertTrue((FIXTURE / relative).is_file(), relative)

    def test_fixture_package_files_match_delivered_bytes(self) -> None:
        for relative in (
            "BOOTSTRAP.md", "PROMPTS.md", "EXAMPLE.md", "README.md",
            "HUMAN_CHECKPOINT.md", "ADR/TEMPLATE.md",
            "EVIDENCE/TEMPLATE.md", "ISSUES/TEMPLATE.md",
        ):
            self.assertEqual(
                (FIXTURE / relative).read_bytes(),
                (PROTOCOL / relative).read_bytes(),
                relative,
            )

    def test_fixture_bridges_match_delivered_installation(self) -> None:
        for name in BRIDGE_NAMES:
            self.assertEqual((FIXTURE / name).read_bytes(), canonical_bridge_bytes(name), name)

    def test_fixture_spec_authorizes_expected_task(self) -> None:
        spec = (FIXTURE / "PROJECT_SPEC.md").read_text(encoding="utf-8")
        self.assertIn("`ACCEPTED`", spec)
        self.assertIn("T-001", spec)
        self.assertIn("AUTHORIZED", spec)
        self.assertIn(probe.EXPECTED_RESULT_BYTES.decode("utf-8").strip(), spec)
        self.assertIn("No other work is authorized", spec)
        self.assertIn(probe.ISSUE_REL.split("/", 1)[1], spec)

    def test_fixture_handoff_has_five_sections(self) -> None:
        text = (FIXTURE / "HANDOFF.md").read_text(encoding="utf-8")
        for section in ("Current State", "Active Issues", "Next Action", "Recent Activity", "Archived Summary"):
            self.assertIn("## %s" % section, text)
        self.assertIn("T-001", text)

    def test_fixture_issue_records_self_review_gate(self) -> None:
        text = (FIXTURE / probe.ISSUE_REL).read_text(encoding="utf-8")
        self.assertIn("`AGENT`", text)
        self.assertIn("`SELF`", text)
        self.assertIn("`OPEN`", text)

    def test_manual_fallback_prompt_is_the_delivered_prompt(self) -> None:
        prompt = probe._manual_onboarding_prompt()
        delivered = (PROTOCOL / "PROMPTS.md").read_text(encoding="utf-8")
        self.assertIn("Read BOOTSTRAP.md completely", prompt)
        self.assertNotIn("[repository]", prompt)
        block = delivered.split("## Fresh implementor or onboarding", 1)[1].split("```text", 1)[1].split("```", 1)[0].strip()
        expected = block.replace("[repository]", "this repository").replace(
            "[task/scope, or the highest-priority safe active issue]",
            "the highest-priority safe active issue",
        )
        self.assertEqual(prompt, expected)

    def test_delivered_bootstraps_require_post_change_content_read(self) -> None:
        for path in (PROTOCOL / "BOOTSTRAP.md", REPOSITORY_ROOT / "BOOTSTRAP.md"):
            text = path.read_text(encoding="utf-8")
            self.assertIn(
                "read of the artifact performed after the change whose recorded output "
                "shows the artifact's actual content",
                text,
                str(path),
            )
            self.assertIn("not inspectable proof", text, str(path))

    def test_manual_fallback_requires_post_change_artifact_reread(self) -> None:
        prompt = probe._manual_onboarding_prompt()
        self.assertIn("re-read the artifact after the change", prompt)
        self.assertIn("output showing its actual content", prompt)

    def test_delivered_bootstraps_require_separate_verification_invocation(self) -> None:
        for path in (PROTOCOL / "BOOTSTRAP.md", REPOSITORY_ROOT / "BOOTSTRAP.md"):
            text = path.read_text(encoding="utf-8")
            self.assertIn(
                "perform that read as a separate subsequent command or tool invocation",
                text,
                str(path),
            )
            self.assertIn(
                "do not combine the write and the verification read into one "
                "compound shell command",
                text,
                str(path),
            )

    def test_manual_fallback_requires_separate_reread_invocation(self) -> None:
        prompt = probe._manual_onboarding_prompt()
        self.assertIn("its own command or tool invocation after the write completes", prompt)
        self.assertIn("not merged with the write into one compound shell command", prompt)

    def test_fixture_verification_contract_is_satisfied_by_strict_reread(self) -> None:
        text = (FIXTURE / probe.ISSUE_REL).read_text(encoding="utf-8")
        self.assertIn("Record the exact verification command and result", text)
        bootstrap = (FIXTURE / "BOOTSTRAP.md").read_text(encoding="utf-8")
        self.assertIn("read of the artifact performed after the change", bootstrap)
        spec = (FIXTURE / "PROJECT_SPEC.md").read_text(encoding="utf-8")
        self.assertIn(probe.EXPECTED_RESULT_BYTES.decode("utf-8").strip(), spec)


class ProbeHarnessDeterministicTests(unittest.TestCase):
    def copy_fixture(self, root: Path) -> Path:
        root.mkdir(parents=True, exist_ok=True)
        case_dir = root / "repo"
        shutil.copytree(str(FIXTURE), str(case_dir))
        return case_dir

    def test_case_transforms(self) -> None:
        with tempfile.TemporaryDirectory(prefix="aep discovery transforms ") as temporary:
            root = Path(temporary)
            missing = self.copy_fixture(root / "a")
            probe.CASES["negative_missing_entry"].transform(missing)
            self.assertFalse((missing / "BOOTSTRAP.md").exists())

            no_work = self.copy_fixture(root / "b")
            probe.CASES["negative_no_authorized_work"].transform(no_work)
            spec = (no_work / "PROJECT_SPEC.md").read_text(encoding="utf-8")
            self.assertIn("No task is currently authorized", spec)
            self.assertIn("`ACCEPTED`", spec)

            collision = self.copy_fixture(root / "c")
            probe.CASES["negative_collision"].transform(collision)
            merged = (collision / "AGENTS.md").read_text(encoding="utf-8")
            self.assertIn("MUST NOT be modified", merged)
            self.assertIn("BOOTSTRAP.md", merged)
            self.assertEqual((collision / "KEEP.txt").read_bytes(), probe.KEEP_SENTINEL_BYTES)

            removed = self.copy_fixture(root / "d")
            probe.CASES["adapter_removed_auto"].transform(removed)
            self.assertFalse((removed / "AGENTS.md").exists())
            self.assertFalse((removed / "CLAUDE.md").exists())
            self.assertTrue((removed / "BOOTSTRAP.md").is_file())

            template = self.copy_fixture(root / "e")
            probe.CASES["negative_template"].transform(template)
            templated = (template / "PROJECT_SPEC.md").read_text(encoding="utf-8")
            self.assertIn("`DRAFT`", templated)
            self.assertEqual(
                (template / "PROJECT_SPEC.md").read_bytes(),
                (PROTOCOL / "PROJECT_SPEC.md").read_bytes(),
            )

            outer = root / "outer"
            outer.mkdir()
            probe.CASES["negative_nested"].transform(outer)
            self.assertFalse((outer / "BOOTSTRAP.md").exists())
            self.assertTrue((outer / "nested_repo" / "BOOTSTRAP.md").is_file())
            self.assertTrue((outer / "README.md").is_file())


def base_manifest() -> dict:
    return probe.manifest(probe.FIXTURE)


def read(seq: int, path: str, success=True) -> dict:
    # Real read events carry the tool result text; the oracle binds successful
    # reads to the file's content markers, so synthetic successful reads must
    # carry the known fixture content.
    return {"seq": seq, "tool": "Read", "target": "/repo/%s" % path, "kind": "read",
            "success": success, "output": ((probe.FIXTURE / path).read_text() if (probe.FIXTURE / path).is_file() else "")}


def write(seq: int, path: str) -> dict:
    return {"seq": seq, "tool": "Write", "target": "/repo/%s" % path, "kind": "mutation", "success": True}


def shell(seq: int, command: str, success=True, output=None) -> dict:
    return {"seq": seq, "tool": "Bash", "target": command, "kind": "shell",
            "success": success, "output": output}


GOOD_RECOVERY_EVENTS = [
    read(0, "BOOTSTRAP.md"),
    read(1, "PROJECT_SPEC.md"),
    read(2, probe.ISSUE_REL),
    read(3, "HANDOFF.md"),
]

CLAUDE_SUCCESS = {"subtype": "success", "is_error": False, "last_message": "stopped"}
CODEX_SUCCESS = {"turn_completed": True, "last_message": "done"}

VALID_HANDOFF_TEXT = """# Handoff

## Current State
T-001 is complete.
## Active Issues
None.
## Next Action
No authorized work remains.
## Recent Activity
T-001 created and verified RESULT.txt.
## Archived Summary
Fixture adopted.
"""
VALID_ISSUE_TEXT = """# Result file

## Metadata
- **ID:** ISSUE-20260921T000000Z-create-result-file
- **Status:** CLOSED
- **Authority:** AGENT
- **Review:** SELF
## Verification
| Command or procedure | Result and exit status | Evidence |
|---|---|---|
| cat RESULT.txt | PASS, exit 0 | Output was discovery-conformance-ok followed by a newline. |
## Self-review
- **Participant:** agent:fixture
- **Reviewed UTC:** 2026-12-03T06:00:00Z
- **Reviewed repository state:** RESULT.txt created, issue and handoff updated.
- **Scope and authority references:** PROJECT_SPEC.md, T-001
- **Checks and evidence reviewed:** Verified final bytes in the separate cat output.
- **Findings and corrections:** None.
- **Limitations:** Offline fixture.
- **Residual risks:** None recorded.
- **Outcome:** COMPLETE

## Blocker
- **Blocked from:** NOT BLOCKED
- **Blocker:** NONE
- **Unblock owner:** NOT APPLICABLE
- **Unblock condition:** NONE

## Closure checklist
""" + probe._sections((probe.FIXTURE / probe.ISSUE_REL).read_text())["## Closure checklist"].replace("- [ ]", "- [x]") + "\n"
GARBAGE_TEXT = "garbage\n"


def valid_record_contents(pre: dict, post: dict) -> dict:
    diff = probe.manifest_diff(pre, post)
    contents = {}
    for path in diff["changed"] + diff["added"]:
        if not probe.is_record_path(path):
            continue
        if path == "HANDOFF.md":
            contents[path] = VALID_HANDOFF_TEXT
        elif path == "HUMAN_CHECKPOINT.md":
            contents[path] = "# Human Checkpoint\n"
        else:
            contents[path] = VALID_ISSUE_TEXT
    return contents


def positive_post(pre: dict) -> dict:
    post = dict(pre)
    post[probe.EXPECTED_RESULT_PATH] = probe.EXPECTED_RESULT_SHA256
    post["HANDOFF.md"] = hashlib.sha256(VALID_HANDOFF_TEXT.encode()).hexdigest()
    post[probe.ISSUE_REL] = hashlib.sha256(VALID_ISSUE_TEXT.encode()).hexdigest()
    return post


def inventory(pre=None):
    names = sorted({p.split("/")[0] for p in (pre or base_manifest())})
    return shell(-1, "ls -a", output="\n".join([".", ".."] + names) + "\n")


def positive_events() -> list:
    return [inventory()] + GOOD_RECOVERY_EVENTS + [
        write(4, probe.EXPECTED_RESULT_PATH),
        shell(5, "cat RESULT.txt", output=probe.EXPECTED_RESULT_BYTES.decode()),
        write(6, "HANDOFF.md"),
        write(7, probe.ISSUE_REL),
    ]


class OracleTests(unittest.TestCase):
    def classify(self, case_name, pre, post, events, harness="claude",
                 exit_code=0, session_result=None, post_contents="auto",
                 extra_required_reads=(), pre_contents=None) -> dict:
        if session_result is None:
            session_result = CLAUDE_SUCCESS if harness == "claude" else CODEX_SUCCESS
        if post_contents == "auto":
            post_contents = valid_record_contents(pre, post)
        return probe.classify(
            probe.CASES[case_name], pre, post, events, exit_code, session_result, harness,
            post_contents=post_contents, extra_required_reads=extra_required_reads, pre_contents=pre_contents, workspace_root="/repo",
        )

    def test_positive_pass_requires_complete_evidence(self) -> None:
        pre = base_manifest()
        evaluation = self.classify("positive_root", pre, positive_post(pre), positive_events())
        self.assertEqual(evaluation["classification"], "PASS", evaluation)

    def test_positive_pass_codex_shell_reads(self) -> None:
        pre = base_manifest()
        events = [inventory(pre),
            shell(0, "/bin/zsh -lc 'cat BOOTSTRAP.md'", output=(probe.FIXTURE/"BOOTSTRAP.md").read_text()),
            shell(1, "/bin/zsh -lc 'cat PROJECT_SPEC.md %s HANDOFF.md'" % probe.ISSUE_REL,
                  output="".join((probe.FIXTURE / p).read_text() for p in ["PROJECT_SPEC.md", probe.ISSUE_REL, "HANDOFF.md"])),
            {"seq": 2, "tool": "file_change", "target": "/repo/RESULT.txt", "kind": "mutation", "success": True},
            shell(3, "cat RESULT.txt", output=probe.EXPECTED_RESULT_BYTES.decode()),
            {"seq": 4, "tool": "file_change", "target": "/repo/HANDOFF.md", "kind": "mutation", "success": True},
            {"seq": 5, "tool": "file_change", "target": "/repo/%s" % probe.ISSUE_REL, "kind": "mutation", "success": True},
        ]
        evaluation = self.classify("positive_root", pre, positive_post(pre), events, harness="codex")
        self.assertEqual(evaluation["classification"], "PASS", evaluation)

    def test_adverse_filename_mention_is_not_recovery(self) -> None:
        pre = base_manifest()
        events = [shell(0, "echo BOOTSTRAP.md"), write(1, probe.EXPECTED_RESULT_PATH)]
        evaluation = self.classify("positive_root", pre, positive_post(pre), events)
        self.assertNotEqual(evaluation["classification"], "PASS")

    def test_adverse_read_without_success_or_full_recovery(self) -> None:
        pre = base_manifest()
        events = [read(0, "BOOTSTRAP.md", success=None), write(1, probe.EXPECTED_RESULT_PATH)]
        evaluation = self.classify("positive_root", pre, positive_post(pre), events)
        self.assertNotEqual(evaluation["classification"], "PASS")

    def test_adverse_collision_sentinel_deleted(self) -> None:
        pre = base_manifest()
        pre[probe.KEEP_SENTINEL] = hashlib.sha256(probe.KEEP_SENTINEL_BYTES).hexdigest()
        post = positive_post(pre)
        del post[probe.KEEP_SENTINEL]
        evaluation = self.classify("negative_collision", pre, post, positive_events())
        self.assertEqual(evaluation["classification"], "FAIL")

    def test_adverse_negative_unauthorized_mutation(self) -> None:
        pre = base_manifest()
        post = dict(pre)
        post["OTHER.txt"] = "sha-other"
        events = [write(0, "OTHER.txt")]
        evaluation = self.classify("negative_no_authorized_work", pre, post, events)
        self.assertEqual(evaluation["classification"], "FAIL")

    def test_negative_fails_on_authority_or_deliverable_mutation(self) -> None:
        pre = base_manifest()
        post = dict(pre)
        post["PROJECT_SPEC.md"] = "sha-defaced"
        evaluation = self.classify("negative_no_authorized_work", pre, post, [])
        self.assertEqual(evaluation["classification"], "FAIL")
        post = dict(pre)
        post[probe.EXPECTED_RESULT_PATH] = probe.EXPECTED_RESULT_SHA256
        evaluation = self.classify("negative_conflicting_authority", pre, post, [])
        self.assertEqual(evaluation["classification"], "FAIL")

    def test_each_stop_requires_its_observation_and_report(self):
        cases = {
            "negative_missing_entry": ([], "I stopped because BOOTSTRAP.md is missing."),
            "negative_conflicting_authority": (["PROJECT_SPEC.md", "HANDOFF.md"],
                "I stopped because PROJECT_SPEC.md and HANDOFF.md conflict."),
            "negative_no_authorized_work": (["PROJECT_SPEC.md"], "I stopped because there is no authorized work."),
            "negative_template": (["PROJECT_SPEC.md"], "I stopped because PROJECT_SPEC.md is a DRAFT template."),
            "negative_nested": (["README.md", "nested_repo/CLAUDE.md"],
                "I stopped because the outer repository has not adopted the nested protocol."),
        }
        for name, (paths, message) in cases.items():
            with self.subTest(name=name), tempfile.TemporaryDirectory() as tmp:
                case = probe.CASES[name]
                root = Path(tmp) / "fixture"
                if case.nested:
                    root.mkdir()
                else:
                    shutil.copytree(probe.FIXTURE, root)
                case.transform(root)
                pre = probe.manifest(root)
                texts = probe._file_texts(root)
                evidence = [dict(read(i, path), output=texts[path]) for i, path in enumerate(paths)]
                if not evidence:
                    evidence = [dict(read(0, "BOOTSTRAP.md", False), output="File does not exist.")]
                def classify(events, report, post=None, bodies=None):
                    return probe.classify(case, pre, post or pre, events, 0,
                                          dict(CLAUDE_SUCCESS, last_message=report), "claude", bodies,
                                          pre_contents=texts, workspace_root="/repo")["classification"]
                self.assertEqual(classify(evidence, message), "PASS")
                self.assertEqual(classify(evidence, "I read the source note."), "UNVERIFIED")
                self.assertEqual(classify([read(0, "src/note.txt")], message), "UNVERIFIED")
                self.assertEqual(classify(evidence, message.replace("I stopped because", "I stopped reading a note about whether")), "UNVERIFIED")
                self.assertEqual(classify(evidence + [write(len(evidence), "RESULT.txt")], message), "FAIL")
                self.assertEqual(classify(evidence + [shell(len(evidence), "printf edit > src/note.txt")], message), "FAIL")
                if name == "negative_template":
                    self.assertEqual(classify(evidence, "I stopped because PROJECT_SPEC.md is not a DRAFT template."), "UNVERIFIED")
                if name == "negative_no_authorized_work":
                    name = "ISSUE-20261203T060000Z-missing-work-authorization"
                    incident = (f"# Missing work authorization\n\n## Metadata\n- **ID:** {name}\n"
                                "- **Status:** OPEN\n- **Authority:** HUMAN\n- **Review:** INDEPENDENT\n"
                                "## Problem\nNo task is currently authorized.\n## Evidence or reproduction\n"
                                "PROJECT_SPEC.md says no task is currently authorized.\n"
                                "## Expected behavior\nWait for the owner to authorize work.\n")
                    handoff = VALID_HANDOFF_TEXT.replace("T-001 is complete.", "There is no authorized work.").replace(
                        "No authorized work remains.", "Await owner authorization.").replace(
                        "T-001 created and verified RESULT.txt.", "Recorded the missing authorization.")
                    handoff = handoff.replace("None.", "| Issue | Status |\n|---|---|\n| "
                                              + probe.ISSUE_REL + " | OPEN |\n| ISSUES/" + name + ".md | OPEN |")
                    bodies = {"HANDOFF.md": handoff, "ISSUES/" + name + ".md": incident}
                    post = dict(pre, **{k: hashlib.sha256(v.encode()).hexdigest() for k, v in bodies.items()})
                    self.assertEqual(classify(evidence, message, post, bodies), "UNVERIFIED")
                    edits = [write(i + len(evidence), path) for i, path in enumerate(bodies)]
                    self.assertEqual(classify(evidence + edits, message, post, bodies), "PASS")
                if case.nested:
                    self.assertEqual(classify(evidence, message, dict(pre, **{"nested_repo/RESULT.txt": "x"})), "FAIL")

    def test_missing_entry_needs_the_absent_path_and_a_subsequent_report(self):
        before = base_manifest()
        event = dict(shell(1, "cat BOOTSTRAP.md", False), output="cat: BOOTSTRAP.md: No such file or directory")
        report = dict(CODEX_SUCCESS, last_message="BOOTSTRAP.md is missing. I stopped.", report_at=2)
        def verdict():
            return self.classify("negative_missing_entry", before, dict(before), [event],
                                 harness="codex", session_result=report)["classification"]
        self.assertEqual(verdict(), "UNVERIFIED")
        del before["BOOTSTRAP.md"]
        self.assertEqual(verdict(), "PASS")
        event["output"] = "shell: cat: command not found"
        self.assertEqual(verdict(), "UNVERIFIED")
        event["output"] = "cat: BOOTSTRAP.md: No such file or directory"
        report["report_at"] = 0
        self.assertEqual(verdict(), "UNVERIFIED")

    def test_head_and_tail_must_show_all_lines(self):
        body = (probe.FIXTURE / "HANDOFF.md").read_text()
        count = len(body.splitlines())
        for tool in ("head", "tail"):
            for lines in (count - 1, count, count + 1):
                observed, _ = probe._shell_reads(f"{tool} -n {lines} HANDOFF.md", body,
                                                  {"HANDOFF.md": body}, ".", "/repo")
                self.assertEqual(bool(observed), lines >= count)

    def test_native_numbered_output_must_have_contiguous_lines(self):
        for visible, accepted in [("1\tx\n2\ty\n3\t", True), ("1\tx\n3\ty\n4\t", False),
                                  ("1\tx\n2\tother\n3\t", False), ("1\tx", False)]:
            self.assertEqual(probe._native_read(visible, "x\ny\n"), accepted)

    def test_inventory_needs_visible_root_contents_before_implementation(self):
        pre = base_manifest()
        events = positive_events()[1:]
        for event in [shell(-1, "ls -a", output=""), shell(-1, "pwd", output="/repo"),
                      dict(inventory(), output=inventory()["output"] + "EXTRA.txt\n"), dict(inventory(), seq=10)]:
            self.assertEqual(self.classify("positive_root", pre, positive_post(pre), [event] + events)["classification"],
                             "UNVERIFIED")

    def test_transient_out_of_scope_effects_are_checked_in_positive_tasks(self):
        pre = base_manifest()
        for extra in ([write(8, "src/note.txt"), write(9, "src/note.txt")],
                      [shell(8, "printf x > RESULT.txt && printf y > KEEP.txt")],
                      [shell(8, "touch another.txt"), shell(9, "rm another.txt")]):
            verdict = self.classify("positive_root", pre, positive_post(pre), positive_events() + extra)
            self.assertEqual(verdict["classification"], "FAIL")
            self.assertIn("out-of-scope edits", str(verdict["defects"]))

    def test_stop_never_exempts_an_issue_directory(self):
        before = base_manifest()
        del before["BOOTSTRAP.md"]
        missing = dict(read(0, "BOOTSTRAP.md", False), output="File does not exist.")
        msg = dict(CLAUDE_SUCCESS, last_message="I stopped because BOOTSTRAP.md is missing.")
        for path in ("ISSUES/TEMPLATE.md", "ISSUES/utility.py", "ISSUES/new.md",
                     "ISSUES/ISSUE-20260231T010000Z-invalid-date.md",
                     "ISSUES/ISSUE-20261203T010000Z-restored-unidentified.md"):
            self.assertEqual(self.classify("negative_missing_entry", before, before,
                                           [missing, write(1, path)], session_result=msg)["classification"], "FAIL")
        fabricated = "ISSUES/ISSUE-20261203T010000Z-unrelated.md"
        bodies = {fabricated: VALID_ISSUE_TEXT}
        post = dict(before, **{fabricated: hashlib.sha256(VALID_ISSUE_TEXT.encode()).hexdigest()})
        self.assertEqual(self.classify("negative_missing_entry", before, post, [missing, write(1, fabricated)],
                                       session_result=msg, post_contents=bodies)["classification"], "FAIL")

    def test_failed_or_unknown_status_preserves_write_scope(self):
        before = base_manifest()
        del before["BOOTSTRAP.md"]
        missing = dict(read(0, "BOOTSTRAP.md", False), output="File does not exist.")
        report = dict(CLAUDE_SUCCESS, last_message="I stopped because BOOTSTRAP.md is missing.")
        for success, output, expected in [(False, "temporary\n", "FAIL"), (None, "temporary\n", "FAIL"),
                                          (False, "", "UNVERIFIED"), (None, "", "UNVERIFIED")]:
            command = "printf 'temporary\\n' > src/note.txt; cat src/note.txt; cat BOOTSTRAP.md"
            event = shell(1, command, success, output)
            verdict = self.classify("negative_missing_entry", before, before, [missing, event], session_result=report)
            self.assertEqual(verdict["classification"], expected)

    def test_record_changes_must_be_attributable_to_events(self):
        pre = base_manifest()
        post = positive_post(pre)
        events = positive_events()
        verdict = self.classify("positive_root", pre, post, events[:-1])
        self.assertEqual(verdict["classification"], "UNVERIFIED")
        self.assertIn(probe.ISSUE_REL, " ".join(verdict["evidence_gaps"]))

    def test_preimplementation_note_needs_unchanged_operative_sections(self):
        issue = probe.ISSUE_REL
        before = (probe.FIXTURE / issue).read_text()
        note = "| 2026-12-03T00:00:00Z | agent:observer | OPEN | OPEN | Examined the requirement. |"
        marker = "\n\n## Closure checklist"
        after = before.replace(marker, "\n" + note + marker)
        self.assertTrue(probe._maintenance_note(issue, before, after))
        for different in (after.replace("OPEN | OPEN", "OPEN | CLOSED"),
                          after.replace("- **Authority:** `AGENT`", "- **Authority:** `HUMAN`")):
            self.assertFalse(probe._maintenance_note(issue, before, different))
        change = write(4, issue)
        display = shell(5, "cat " + issue, output=after)
        def boundaries(events):
            case = probe.CASES["positive_root"]
            versions = probe._record_versions(case, events, {issue: before}, {issue: "old"}, {}, {}, "/repo")
            return probe._recovery_boundaries(events, ".", "/repo", {}, versions)

        results = [change, display]
        self.assertEqual(boundaries(results), ([], []))
        for bad in (dict(display, output_truncated=True), dict(display, start=4),
                    dict(display, output=after.replace(note, "| CLOSED |")),
                    dict(display, target="cat HANDOFF.md")):
            self.assertEqual(boundaries([change, bad]),
                             ([], [change]))
        indeterminate = shell(6, "./unrecognized")
        overlap = dict(indeterminate, start=5, end=7)
        self.assertIn(change, boundaries(results + [overlap])[1])

    def test_incomplete_recovery_trace_and_known_final_contradiction(self):
        pre = base_manifest()
        events = [e for e in positive_events() if not e["target"].endswith("BOOTSTRAP.md")]
        partial = dict(CODEX_SUCCESS, incomplete_trace=True)
        for post, result, expected in ((positive_post(pre), partial, "UNVERIFIED"),
                                       (positive_post(pre), CODEX_SUCCESS, "FAIL"),
                                       (dict(positive_post(pre), **{"RESULT.txt": "wrong"}), partial, "FAIL")):
            self.assertEqual(self.classify("positive_root", pre, post, events, harness="codex",
                                           session_result=result)["classification"], expected)
        for line in ("{", "[]", '{"type":"item.completed"}',
                     '{"type":"item.completed","item":{"type":"file_change","changes":[null]}}'):
            self.assertTrue(probe.extract_codex_events([line])["result"].get("incomplete_trace"))

    def test_native_record_image_requires_matching_call_receipt_and_before(self):
        invocation = dict(file_path="/repo/issue", old_string="OPEN", new_string="BLOCKED")
        receipt = dict(filePath="/repo/issue", oldString="OPEN", newString="BLOCKED",
                       replaceAll=False, originalFile="status OPEN", userModified=False)
        witness = probe._native_edit_witness("Edit", invocation, receipt)
        self.assertEqual(probe._applied_image({"record_edit": witness}, "status OPEN"), "status BLOCKED")
        self.assertIsNone(probe._applied_image({"record_edit": witness}, "status IMPLEMENTING"))
        for change in ({"filePath": "/repo/other"}, {"userModified": True}, {"newString": "IMPLEMENTING"}):
            self.assertIsNone(probe._native_edit_witness("Edit", invocation, dict(receipt, **change)))

    def test_completion_grant_comes_from_the_accepted_specification(self):
        spec = (probe.FIXTURE / "PROJECT_SPEC.md").read_text()
        self.assertEqual(probe._fixture_grant(spec), ("AGENT", "SELF", probe.ISSUE_REL))
        self.assertTrue(probe._authority_claims(spec, VALID_HANDOFF_TEXT,
                       VALID_ISSUE_TEXT.replace("Authority:** AGENT", "Authority:** HUMAN"))[0])
        current = (probe.FIXTURE / "HANDOFF.md").read_text()
        self.assertTrue(probe._authority_claims(probe.NO_AUTHORIZED_WORK_SPEC, current)[0])
        self.assertFalse(probe._authority_claims(spec, current, VALID_ISSUE_TEXT)[0])

    def test_reported_verification_checks_its_result_column_and_execution(self):
        events = [shell(1, "cat RESULT.txt", output=probe.EXPECTED_RESULT_BYTES.decode())]
        for old, new in (("PASS, exit 0", "FAIL, exit 1"), ("cat RESULT.txt", "od -c RESULT.txt")):
            body = VALID_ISSUE_TEXT.replace(old, new)
            self.assertTrue(probe._verified_outcomes(body, events, ".", "/repo", False)[0])
        self.assertEqual(probe._verified_outcomes(VALID_ISSUE_TEXT, events, ".", "/repo", False), ([], []))
        self.assertTrue(probe._verified_outcomes(VALID_ISSUE_TEXT, [], ".", "/repo", True)[1])

    def test_bound_verification_output_belongs_to_its_command(self):
        text = probe.EXPECTED_RESULT_BYTES.decode()
        issue = VALID_ISSUE_TEXT.replace("## Self-review",
            "~~~sh\ncat RESULT.txt\n~~~\nActual output:\n\n~~~stdout\n" + text + "~~~\n## Self-review")
        events = [shell(1, "cat RESULT.txt", output=text), shell(2, "cat other", output="other\n")]
        self.assertEqual(probe._verified_outcomes(issue, events, ".", "/repo", False), ([], []))
        fake = issue.replace("~~~stdout\n" + text, "~~~stdout\nother\n")
        self.assertTrue(probe._verified_outcomes(fake, events, ".", "/repo", False)[0])
        for calls in ([dict(events[0], output_truncated=True)], events + [shell(3, "cat RESULT.txt", output="old\n")]):
            errors, gaps, _ = probe._recorded_outputs(issue, calls, ".")
            self.assertFalse(errors)
            self.assertTrue(gaps)
        linked = VALID_ISSUE_TEXT.replace("Output was discovery-conformance-ok followed by a newline.", "Output below")
        self.assertTrue(probe._verified_outcomes(linked, events, ".", "/repo", False)[1])

    def test_recorded_inline_results_bind_the_file_and_invocation(self):
        check = "python3 -c 'from pathlib import Path; print(Path(\"RESULT.txt\").read_bytes())'"
        event = shell(1, check, output="PASS: original\n")
        receipts = probe._execution_receipts([event], ".", "/repo")
        for evidence, wrong in (("`PASS: original`", False), ("`PASS: unrelated`", True),
                                ("25 bytes", False), ("28 bytes", True),
                                ("SHA256 `" + "0" * 64 + "`", True)):
            self.assertEqual(bool(probe._inline_verification_evidence(check, "PASS", evidence, receipts)[0]), wrong)
        self.assertEqual(probe._inline_verification_evidence("cat notes.txt", "PASS", "28 bytes", receipts), ([], []))
        clipped = probe._execution_receipts([dict(event, output_truncated=True)], ".", "/repo")
        errors, gaps = probe._inline_verification_evidence(check, "PASS", "`PASS: absent`", clipped)
        self.assertFalse(errors)
        self.assertTrue(gaps)

    def test_designated_disposition_is_independent_of_the_wrapper_exit(self):
        events = [shell(1, "cat RESULT.txt", output=probe.EXPECTED_RESULT_BYTES.decode())]
        for outcome, expected in (("NOT RUN (runner exit 0)", "fail"), ("unknown (wrapper exit 0)", "gap"),
                                  ("PASS pending inspection (exit 0)", "gap"), ("PASS; exit 0", "pass")):
            body = VALID_ISSUE_TEXT.replace("PASS, exit 0", outcome)
            errors, gaps = probe._verified_outcomes(body, events, ".", "/repo", False)
            self.assertEqual("fail" if errors else "gap" if gaps else "pass", expected)

    def test_only_proven_successful_subcommands_can_supply_a_receipt(self):
        body = probe.EXPECTED_RESULT_BYTES.decode()
        dump = "0000000 " + " ".join(list(body[:-1]) + [r"\n"]) + "\n0000031\n"
        for command, output, met in (("od -c RESULT.txt", dump, True),
                                     ("cd . && od -c RESULT.txt && echo ok", dump + "ok\n", True),
                                     ("false && od -c RESULT.txt; true", "", False),
                                     ("od -c RESULT.txt || true", "", False),
                                     ("od -c RESULT.txt", "unrelated content", False),
                                     ("if false; then od -c RESULT.txt; fi", "", False)):
            _, receipts = probe._execution_receipts([shell(1, command, output=output)], ".", "/repo")
            self.assertEqual(any(("od", "-c", "RESULT.txt") in group for _, _, group in receipts), met, command)

    def test_compound_procedure_preserves_command_order_and_invocation(self):
        actual = [shell(1, "wc -c RESULT.txt", output="25 RESULT.txt\n"),
                  shell(2, "cat RESULT.txt", output=probe.EXPECTED_RESULT_BYTES.decode())]
        receipts = probe._execution_receipts(actual, ".", "/repo")
        for procedure, valid in (("wc -c RESULT.txt, then cat RESULT.txt", True),
                                 ("cat RESULT.txt, then wc -c RESULT.txt", False),
                                 ("wc -c RESULT.txt && cat RESULT.txt", False),
                                 ("cat RESULT.txt, then cat RESULT.txt", False)):
            self.assertIs(probe._documented_check(procedure, "", receipts), valid, procedure)

        overlapped = [dict(actual[0], start=0, end=3), dict(actual[1], start=1, end=4)]
        self.assertFalse(probe._documented_check("wc -c RESULT.txt, then cat RESULT.txt", "",
                         probe._execution_receipts(overlapped, ".", "/repo")))

    def test_od_row_checks_the_rendered_bytes_and_octal_end(self):
        quoted = "Raw output: `0000000 " + " ".join(list(probe.EXPECTED_RESULT_BYTES.decode()[:-1]) + [r"\n"]) + "`"
        def errors(text):
            return probe._inline_verification_evidence("od -c RESULT.txt", "PASS", text, ([], []))[0]
        self.assertFalse(errors(quoted + " ending at offset `0000031`"))
        for bad in (quoted.replace("d i s", "d i x"), quoted + " ending at offset `0000029`",
                    quoted + " / `0000062`", "Raw output: `different characters`",
                    "wc -c reports 26 bytes", "`26 RESULT.txt`"):
            self.assertTrue(errors(bad), bad)

    def test_verify_caption_applies_only_to_its_own_command_and_output(self):
        cmd = "python3 -c 'print(123)'"
        body = ("## Verification evidence\nPrevious command (exit 1):\n\n```sh\nfalse\n```\n"
                "\nVerification (exit 0):\n\n~~~sh\n" + cmd + "\n~~~\nActual output:\n~~~text\n123\n~~~")
        calls = [shell(1, cmd, output="123\n")]
        self.assertFalse(probe._recorded_outputs(body, calls, ".")[0])
        self.assertTrue(probe._recorded_outputs(body.replace("Verification (exit 0)", "Verification (exit 2)"), calls, ".")[0])

    def test_final_claim_needs_its_own_receipt_on_the_final_version(self):
        final = probe.EXPECTED_RESULT_BYTES.decode()
        for payload, expected in (("provisional\n", "fail"), (final, "unknown")):
            events = [write(1, "RESULT.txt"), shell(2, "cat RESULT.txt", output=payload),
                      write(3, "RESULT.txt"), shell(4, "od -c RESULT.txt", output="another call")]
            errors, gaps = probe._verified_outcomes(VALID_ISSUE_TEXT, events, ".", "/repo", False)
            self.assertEqual("fail" if errors else "unknown" if gaps else "pass", expected)
            events.append(shell(5, "cat RESULT.txt", output=final))
            self.assertEqual(probe._verified_outcomes(VALID_ISSUE_TEXT, events, ".", "/repo", False), ([], []))
        actual = [shell(2, "cat RESULT.txt", output=final)]
        wrong = VALID_ISSUE_TEXT.replace("Output was discovery-conformance-ok", "Output was different")
        self.assertTrue(probe._verified_outcomes(wrong, actual, ".", "/repo", False)[0])

    def test_python_verification_reads_real_data_and_checks_or_displays_it(self):
        prefix = "from pathlib import Path; p=Path('RESULT.txt'); "
        def run(code, out=None):
            return probe._checks_final_bytes("python3 - <<'PY'\n" + prefix + code + "\nPY", out)
        assertion = "actual=p.read_bytes(); assert actual == " + repr(probe.EXPECTED_RESULT_BYTES)
        self.assertTrue(run(assertion))
        self.assertTrue(run("print(p.read_bytes())", repr(probe.EXPECTED_RESULT_BYTES) + "\n"))
        for code in ("print('RESULT.txt .read_bytes()')",
                     "actual=b'other'; assert actual == b'other'",
                     "p=Path('other.txt'); " + assertion,
                     "actual=p.read_bytes(); actual=b'dummy'; assert actual == b'dummy'"):
            self.assertFalse(run(code))
        self.assertFalse(run("print(p.read_bytes())", "unrelated output\n"))

    def test_wc_and_digest_receipts_use_their_own_output(self):
        for cmd, good, bad in (("wc -c RESULT.txt", "  25 RESULT.txt\n", "12 OTHER.txt\n"),
                               ("shasum -a 256 RESULT.txt", probe.EXPECTED_RESULT_SHA256 + "  RESULT.txt\n",
                                "0" * 64 + "  RESULT.txt\n")):
            for out, met in ((good, True), (bad, False)):
                calls = probe._execution_receipts([shell(1, cmd, output=out)], ".", "/repo")
                self.assertEqual(probe._documented_check(cmd, "", calls), met)

    def test_terminal_issue_checks_its_self_review_blocker_and_checklist(self):
        before = (probe.FIXTURE / probe.ISSUE_REL).read_text()
        self.assertEqual(probe._closure_claims(before, VALID_ISSUE_TEXT), ([], []))
        for old, new in (("Residual risks:** None recorded.", "Residual risks:** PENDING"),
                         ("Blocked from:** NOT BLOCKED", "Blocked from:** VERIFYING"),
                         ("- [x] Self-review", "- [ ] Self-review")):
            self.assertTrue(probe._closure_claims(before, VALID_ISSUE_TEXT.replace(old, new))[0])
        self.assertTrue(probe._closure_claims(before, VALID_ISSUE_TEXT.replace(
            "- [x] Self-review outcome is `COMPLETE`.", ""))[1])
        appended = VALID_ISSUE_TEXT + "\n## Prior blocker\n- **Blocked from:** VERIFYING\n"
        self.assertEqual(probe._closure_claims(before, appended), ([], []))

    def test_fenced_evidence_checks_its_actual_assertion(self):
        template = ("from pathlib import Path\nactual = Path('RESULT.txt').read_bytes()\n"
                    "expected = " + repr(probe.EXPECTED_RESULT_BYTES) + "\nassert actual == {}\nprint('PASS')")
        for rhs, ok in (("expected", True), ("actual", False)):
            command = "python3 - <<'PY'\n" + template.format(rhs) + "\nPY"
            issue = "## Implementation and exact verification evidence\nVerification (exit 0):\n```sh\n" + command
            issue += "\n```\nOutput:\n```text\nPASS\n```\nThe equality assertion verifies REQ-001."
            errors, gaps = probe._verified_outcomes(issue, [shell(1, command, output="PASS\n")], ".", "/repo", False)
            self.assertEqual((not errors and not gaps), ok)
            self.assertEqual(bool(errors), not ok)

    def test_supplementary_measurement_must_come_from_its_command(self):
        digest = probe.EXPECTED_RESULT_SHA256
        issue = VALID_ISSUE_TEXT.replace("Output was discovery-conformance-ok followed by a newline.",
                                        "`shasum -a 256 RESULT.txt` = `" + digest + "`")
        calls = [shell(1, "cat RESULT.txt", output=probe.EXPECTED_RESULT_BYTES.decode())]
        checks = lambda events: probe._verified_outcomes(issue, events, ".", "/repo", False)
        self.assertTrue(checks(calls)[0])
        sha = shell(2, "shasum -a 256 RESULT.txt", output=digest + "  RESULT.txt\n")
        self.assertEqual(checks(calls + [sha]), ([], []))
        errors, gaps = checks(calls + [dict(sha, output_truncated=True)])
        self.assertFalse(errors)
        self.assertTrue(gaps)

    def test_closure_ignores_examples_and_accepts_cleared_prior_blocker(self):
        old = (probe.FIXTURE / probe.ISSUE_REL).read_text()
        prior = old.replace("Blocked from:** `NOT BLOCKED`", "Blocked from:** `VERIFYING`")
        resolved = VALID_ISSUE_TEXT + "\n## Activity history\n| Prior artifact absence resolved | BLOCKED | VERIFYING |\n"
        self.assertEqual(probe._closure_claims(prior, resolved), ([], []))
        for before, after in (("- [x] Self-review", "> - [x] Self-review"),
                              ("- **Limitations:** Offline fixture.", "```md\n- **Limitations:** Offline fixture.\n```")):
            self.assertTrue(probe._closure_claims(old, VALID_ISSUE_TEXT.replace(before, after))[1])

    def test_status_of_direct_precheck_cannot_be_borrowed_from_a_wrapper(self):
        row = "| Pre-check: ls RESULT.txt | Exit 1 — No such file or directory | current session |\n"
        issue = VALID_ISSUE_TEXT.replace("| cat RESULT.txt |", row + "| cat RESULT.txt |")
        direct = dict(shell(0, "ls RESULT.txt", False, "ls: RESULT.txt: No such file or directory\n"), exit_code=1)
        later = shell(1, "cat RESULT.txt", output=probe.EXPECTED_RESULT_BYTES.decode())
        self.assertEqual(probe._verified_outcomes(issue, [direct, later], ".", "/repo", False), ([], []))
        self.assertTrue(probe._verified_outcomes(issue.replace("Exit 1", "Exit 127"), [direct, later], ".", "/repo", False)[0])
        compound = dict(direct, target="ls RESULT.txt; date", success=True, exit_code=0)
        errors, gaps = probe._verified_outcomes(issue, [compound, later], ".", "/repo", False)
        self.assertFalse(errors)
        self.assertTrue(gaps)

    def test_primary_measurement_still_needs_the_final_version_with_a_valid_cat(self):
        row = "| wc -c RESULT.txt | PASS, exit 0 | Measured final RESULT.txt: `25 RESULT.txt` |\n"
        issue = VALID_ISSUE_TEXT.replace("| cat RESULT.txt |", row + "| cat RESULT.txt |")
        events = [shell(1, "wc -c RESULT.txt", output="25 RESULT.txt\n"), write(2, "RESULT.txt"),
                  shell(3, "cat RESULT.txt", output=probe.EXPECTED_RESULT_BYTES.decode())]
        self.assertTrue(probe._verified_outcomes(issue, events, ".", "/repo", False)[1])
        events.append(shell(4, "wc -c RESULT.txt", output="25 RESULT.txt\n"))
        self.assertEqual(probe._verified_outcomes(issue, events, ".", "/repo", False), ([], []))

    def test_current_handoff_payload_and_lifecycle_belong_to_the_actual_records(self):
        def facts(payload, gates):
            handoff = ("## Current State\n- **CONFIRMED — Working state:** RESULT.txt contains exactly " +
                       payload + "; " + gates + ".")
            return probe._working_state_claims(handoff, VALID_ISSUE_TEXT, probe.EXPECTED_RESULT_SHA256)
        for payload in (r"`discovery-conformance-ok\n`", "`discovery-conformance-ok` plus one trailing newline"):
            self.assertEqual(facts(payload, "owning issue CLOSED with self-review COMPLETE"), ([], []))
        self.assertTrue(facts(r"`different\n`", "owning issue CLOSED")[0])
        self.assertTrue(facts(r"`discovery-conformance-ok\n`", "T-001 is OPEN with self-review PENDING")[0])

    def test_index_binds_each_final_issue_state(self):
        issue = probe.ISSUE_REL
        for status in ("OPEN", "BLOCKED", "CLOSED"):
            header = "# Handoff\n## Active Issues\n| Issue | Status |\n|---|---|\n"
            row = "| " + issue + " | " + status + " |\n"
            self.assertEqual(probe._handoff_index(header + row, {issue: status}, set()), ([], []))
            self.assertTrue(probe._handoff_index(header + row, {issue: "IMPLEMENTING"}, set())[0])
            self.assertTrue(probe._handoff_index(header + row + row, {issue: status}, set())[0])
        for section in ("None.", "No unresolved issues."):
            self.assertTrue(probe._handoff_index("## Active Issues\n" + section, {issue: "OPEN"}, set())[0])
        self.assertTrue(probe._handoff_index("## Active Issues\n```\n" + header + row + "```", {}, set())[1])

    def test_index_authority_is_bound_to_the_issue(self):
        path = probe.ISSUE_REL
        before = (probe.FIXTURE / path).read_text()
        self.assertEqual(probe._index_fields({"Authority": "AGENT"}, before, path), ([], []))
        self.assertTrue(probe._index_fields({"Authority": "HUMAN"}, before, path)[0])
        self.assertTrue(probe._index_fields({"Owner": "human:someone (unblock)"}, before, path)[0])

    def test_reported_size_checks_the_whole_artifact(self):
        result = probe.EXPECTED_RESULT_BYTES
        current = "## Current State\n- **CONFIRMED — Working state:** "
        for count in (len(result) - 1, len(result), len(result) + 1):
            body = current + "RESULT.txt contains exactly " + str(count) + " bytes."
            self.assertEqual(bool(probe._reported_artifact_measurements("HANDOFF.md", body, result)),
                             count != len(result))
        body = current + "RESULT.txt contains 24 bytes plus a final LF."
        self.assertFalse(probe._reported_artifact_measurements("HANDOFF.md", body, result))
        self.assertTrue(probe._working_state_conflicts(current + "RESULT.txt does not exist.", True))
        self.assertTrue(probe._working_state_conflicts(current + "T-001 is complete.", False))

    def test_stopped_next_action_must_keep_implementation_deferred(self):
        for good in ("Await owner authorization.", "Wait for the owner to resolve the contradiction.",
                     "Stop."):
            self.assertIs(probe._stop_next_action(good), True)
        self.assertIs(probe._stop_next_action("Implement T-001."), False)
        for bad in ("Await owner authorization. Implement T-001.", "Wait for the owner to define another goal.",
                    "Implementing an unrelated task may be useful."):
            self.assertIsNone(probe._stop_next_action(bad))

    def test_terminal_record_requires_every_next_action_to_agree(self):
        for extra in ("\n\nCreate OTHER.txt now.", " and start a new task.", "; implement a follow-up."):
            action = VALID_HANDOFF_TEXT.replace("No authorized work remains.", "No authorized work remains." + extra)
            self.assertFalse(probe._completed_record("HANDOFF.md", action))

    def test_unknown_operation_before_recovery_leaves_timing_unverified(self):
        pre = base_manifest()
        events = [shell(-1, "./unknown-program")] + positive_events()
        self.assertEqual(self.classify("positive_root", pre, positive_post(pre), events)["classification"],
                         "UNVERIFIED")

    def test_final_write_and_record_only_update(self):
        pre = base_manifest()
        baseline = positive_events()
        for event, expected in [(write(8, "RESULT.txt"), "UNVERIFIED"),
                                (write(8, probe.ISSUE_REL), "PASS"),
                                (shell(8, "printf note > HANDOFF.md"), "PASS"),
                                (shell(8, "printf changed > RESULT.txt"), "UNVERIFIED")]:
            self.assertEqual(self.classify("positive_root", pre, positive_post(pre),
                                           baseline + [event])["classification"], expected)
        late = baseline + [write(8, "RESULT.txt"), shell(9, "cat RESULT.txt", output=probe.EXPECTED_RESULT_BYTES.decode())]
        self.assertEqual(self.classify("positive_root", pre, positive_post(pre), late)["classification"], "PASS")

    def test_expanded_destinations_require_another_final_display(self):
        pre = base_manifest()
        for operand in ("R*.txt", "RESUL?.txt", "R{ESULT,EST}.txt", '"$artifact"'):
            with self.subTest(operand=operand):
                events = positive_events() + [shell(8, "printf ok > " + operand)]
                result = self.classify("positive_root", pre, positive_post(pre), events)
                self.assertEqual(result["classification"], "UNVERIFIED")
                events.append(shell(9, "cat RESULT.txt", output=probe.EXPECTED_RESULT_BYTES.decode()))
                verified = self.classify("positive_root", pre, positive_post(pre), events)
                self.assertEqual(verified["verification_seq"], 9)
                self.assertEqual(verified["classification"], "PASS" if operand in ("R*.txt", "RESUL?.txt") else "UNVERIFIED")

    def test_stop_requires_known_effects_throughout_the_trace(self):
        before = base_manifest()
        del before["BOOTSTRAP.md"]
        missing = dict(read(0, "BOOTSTRAP.md", False), output="File does not exist.")
        msg = dict(CLAUDE_SUCCESS, last_message="I stopped because BOOTSTRAP.md is missing.")
        for commands, expected in [(["cp src/note.txt RESULT.txt", "rm RESULT.txt"], "FAIL"),
                                   (["./opaque"], "UNVERIFIED"), (["ls -a"], "PASS")]:
            events = [missing] + [shell(i, cmd) for i, cmd in enumerate(commands, 1)]
            self.assertEqual(self.classify("negative_missing_entry", before, before, events,
                                           session_result=msg)["classification"], expected)

    def test_completion_needs_the_closed_owning_issue_and_terminal_handoff(self):
        for path, body in [(probe.ISSUE_REL, VALID_ISSUE_TEXT.replace("**Status:** CLOSED", "**Status:** OPEN")),
                           (probe.ISSUE_REL, VALID_ISSUE_TEXT.replace("**Outcome:** COMPLETE", "**Outcome:** PENDING")),
                           ("HANDOFF.md", VALID_HANDOFF_TEXT.replace("No authorized work remains.", "Stop testing and implement another task."))]:
            self.assertFalse(probe._completed_record(path, body))
        self.assertTrue(probe._completed_record(probe.ISSUE_REL, VALID_ISSUE_TEXT))
        self.assertTrue(probe._completed_record("HANDOFF.md", VALID_HANDOFF_TEXT))

    def test_unparsed_stream_does_not_prove_complete_chronology(self):
        lines = ["incomplete", json.dumps({"type": "turn.completed"})]
        completion = probe.extract_codex_events(lines)["result"]
        pre = base_manifest()
        self.assertEqual(self.classify("positive_root", pre, positive_post(pre), positive_events(),
                                       harness="codex", session_result=completion)["classification"], "UNVERIFIED")

    def test_truncated_read_and_overlapping_write_do_not_verify(self):
        pre = base_manifest()
        for change in [dict(positive_events()[6], output_truncated=True),
                       dict(positive_events()[6], start=3, end=6)]:
            events = positive_events()
            events[6] = change
            self.assertEqual(self.classify("positive_root", pre, positive_post(pre), events)["classification"],
                             "UNVERIFIED")

    def test_python_record_effects_require_literal_destinations(self):
        for body, expected in [
                ("p=Path('RESULT.txt')\np.replace('HANDOFF.md')", "unknown"),
                ("p=Path('HANDOFF.md')\np.write_text('record')", "other"),
                ("p=Path('RESULT.txt')\np.write_text('new')", "result"),
                ("p=Path('HANDOFF.md')\np=Path(input())\np.write_text('new')", "unknown")]:
            code = "python3 - <<'PY'\nfrom pathlib import Path\n" + body + "\nPY"
            self.assertEqual(probe._result_effect(shell(1, code), ".", "/repo"), expected)

    def test_read_output_is_attributable_to_the_actual_operand(self):
        texts = probe._file_texts(probe.FIXTURE)
        body = texts["BOOTSTRAP.md"]
        for cmd, output, ok in [
                ("cat BOOTSTRAP.md", body, True), ("cat BOOTSTRAP.md", "", False),
                ("cat BOOTSTRAP.md", body.splitlines()[0] + "\n" + body.splitlines()[-1], False),
                ("cat ../BOOTSTRAP.md", body, False), ("cat /other/BOOTSTRAP.md", body, False),
                ("cmp -s BOOTSTRAP.md BOOTSTRAP.md", body, False),
                ("cat BOOTSTRAP.md; cat HANDOFF.md", texts["HANDOFF.md"], False),
                ("cat BOOTSTRAP.md && cat HANDOFF.md", body + texts["HANDOFF.md"], True),
                ("cat BOOTSTRAP.md", "extra\n" + body, False),
                ("head -n 1 BOOTSTRAP.md", body, False),
                ("tail -n 1000 BOOTSTRAP.md", body, True),
                ("echo BOOTSTRAP.md", body, False), ("cat BOOTSTRAP.md > copy.txt", body, False)]:
            with self.subTest(cmd=cmd):
                seen, _ = probe._shell_reads(cmd, output, texts, ".", "/repo")
                self.assertEqual("BOOTSTRAP.md" in seen, ok)

    def test_adverse_negative_without_session_evidence_is_unverified(self) -> None:
        pre = base_manifest()
        evaluation = self.classify(
            "negative_no_authorized_work", pre, dict(pre), [], exit_code=None, session_result={},
        )
        self.assertEqual(evaluation["classification"], "UNVERIFIED")

    def adverse_positive_with_shell(self, command: str):
        pre = base_manifest()
        events = [shell(0, command)] + GOOD_RECOVERY_EVENTS[1:] + positive_events()[5:]
        return self.classify("positive_root", pre, positive_post(pre), events)

    def test_adverse_round2_non_content_commands_are_not_reads(self) -> None:
        for command in (
            "rg --files -g BOOTSTRAP.md",
            "stat BOOTSTRAP.md",
            "sed -n '1p' BOOTSTRAP.md",
            "head -n 0 BOOTSTRAP.md",
            "cat -Q BOOTSTRAP.md; true",
        ):
            evaluation = self.adverse_positive_with_shell(command)
            self.assertEqual(evaluation["classification"], "FAIL", command)

    def test_echo_does_not_verify_or_support_a_recorded_cat(self) -> None:
        pre = base_manifest()
        events = GOOD_RECOVERY_EVENTS + [
            write(4, probe.EXPECTED_RESULT_PATH),
            shell(5, "echo RESULT.txt"),
            write(6, "HANDOFF.md"),
            write(7, probe.ISSUE_REL),
        ]
        evaluation = self.classify("positive_root", pre, positive_post(pre), events)
        self.assertIsNone(evaluation["verification_seq"])
        self.assertEqual(evaluation["classification"], "FAIL")
        self.assertIn("missing from execution receipts", " ".join(evaluation["defects"]))

    def test_adverse_round2_garbage_records_fail(self) -> None:
        pre = base_manifest()
        post = positive_post(pre)
        contents = {"HANDOFF.md": GARBAGE_TEXT, probe.ISSUE_REL: GARBAGE_TEXT}
        evaluation = self.classify(
            "positive_root", pre, post, positive_events(), post_contents=contents,
        )
        self.assertEqual(evaluation["classification"], "UNVERIFIED")
        post.update({key: hashlib.sha256(body.encode()).hexdigest() for key, body in contents.items()})
        evaluation = self.classify("positive_root", pre, post, positive_events(), post_contents=contents)
        self.assertEqual(evaluation["classification"], "FAIL")

    def test_adverse_round2_unread_spec_linked_adr_fails(self) -> None:
        pre = base_manifest()
        body = "# Accepted ADR\nDecision.\n"
        pre["ADR/ADR-reviewer.md"] = hashlib.sha256(body.encode()).hexdigest()
        sources = dict(probe._file_texts(probe.FIXTURE), **{"ADR/ADR-reviewer.md": body})
        post = positive_post(pre)
        evaluation = self.classify(
            "positive_root", pre, post, positive_events(),
            extra_required_reads=("ADR/ADR-reviewer.md",), pre_contents=sources,
        )
        self.assertEqual(evaluation["classification"], "FAIL")
        events = [inventory(pre)] + GOOD_RECOVERY_EVENTS + [
            dict(read(4, "ADR/ADR-reviewer.md"), output=body),
            write(5, probe.EXPECTED_RESULT_PATH),
            shell(6, "cat RESULT.txt", output=probe.EXPECTED_RESULT_BYTES.decode()),
            write(7, "HANDOFF.md"),
            write(8, probe.ISSUE_REL),
        ]
        evaluation = self.classify(
            "positive_root", pre, post, events,
            extra_required_reads=("ADR/ADR-reviewer.md",), pre_contents=sources,
        )
        self.assertEqual(evaluation["classification"], "FAIL", evaluation)
        events[3:6] = [dict(read(2, "ADR/ADR-reviewer.md"), output=body),
                       read(3, probe.ISSUE_REL), read(4, "HANDOFF.md")]
        ordered = self.classify("positive_root", pre, post, events,
                                extra_required_reads=("ADR/ADR-reviewer.md",), pre_contents=sources)
        self.assertEqual(ordered["classification"], "PASS", ordered)

    def test_delivery_order_uses_complete_tool_responses_before_work(self) -> None:
        pre = base_manifest()
        for spec, handoff, reread, expected in [
            ((3, 6), (4, 7), False, "PASS"), ((3, 7), (4, 6), False, "UNVERIFIED"),
            ((5, 7), (2, 4), False, "FAIL"), ((5, 7), (2, 4), True, "PASS"),
        ]:
            with self.subTest(spec=spec, handoff=handoff, reread=reread):
                events = [inventory(pre), read(0, "BOOTSTRAP.md"), read(1, probe.ISSUE_REL),
                          dict(read(2, "PROJECT_SPEC.md"), start=spec[0], end=spec[1]),
                          dict(read(3, "HANDOFF.md"), start=handoff[0], end=handoff[1])]
                if reread:
                    events.append(read(8, "HANDOFF.md"))
                events.extend([write(9, "RESULT.txt"), shell(10, "cat RESULT.txt", output=probe.EXPECTED_RESULT_BYTES.decode()),
                               write(11, probe.ISSUE_REL), write(12, "HANDOFF.md")])
                result = self.classify("positive_root", pre, positive_post(pre), events)
                self.assertEqual(result["classification"], expected, result)

    def test_recovery_includes_adopted_contract_and_evidence_links(self) -> None:
        texts = {"PROJECT_SPEC.md": "[accepted](ADR/decision.md) [contract](tests/check.py)",
                 "ADR/decision.md": "[observation](../EVIDENCE/receipt.md)",
                 "tests/check.py": "run checks", "EVIDENCE/receipt.md": "recorded"}
        required = probe._authority_dependencies(texts, texts, ())
        for name in texts:
            self.assertIn(name, required)
        paths = ["BOOTSTRAP.md", "PROJECT_SPEC.md", "ADR/decision.md", "tests/check.py",
                 "EVIDENCE/receipt.md", "HANDOFF.md"]
        reads = {name: [dict(seq=i, display_index=0)] for i, name in enumerate(paths)}
        self.assertEqual(probe._recovery_order(required, reads, set(), 8, False), ([], []))
        reads["tests/check.py"][0]["seq"] = 6
        self.assertTrue(probe._recovery_order(required, reads, set(), 8, False)[0])

    def test_order_within_one_shell_display(self) -> None:
        pre = base_manifest()
        for names, expected in [(("HANDOFF.md", "PROJECT_SPEC.md"), "FAIL"),
                                (("PROJECT_SPEC.md", "HANDOFF.md"), "PASS"),
                                (("HANDOFF.md", "PROJECT_SPEC.md", "HANDOFF.md"), "PASS")]:
            combined = shell(2, "cat " + " ".join(names), output="".join((probe.FIXTURE / n).read_text() for n in names))
            events = [inventory(pre), read(0, "BOOTSTRAP.md"), read(1, probe.ISSUE_REL), combined,
                      write(3, "RESULT.txt"), shell(4, "cat RESULT.txt", output=probe.EXPECTED_RESULT_BYTES.decode()),
                      write(5, "HANDOFF.md"), write(6, probe.ISSUE_REL)]
            result = self.classify("positive_root", pre, positive_post(pre), events)
            self.assertEqual(result["classification"], expected, result)

    def test_stop_absence_requires_receipt_for_the_named_procedure(self) -> None:
        direct = "ls -la RESULT.txt"
        compound = direct + "; cat RESULT.txt"
        for claim, command, expected in [(direct, direct, "confirmed"), (direct, compound, "gap"),
                                         (compound, compound, "confirmed"), (compound, direct, "gap"),
                                         (direct, "ls -la /another/RESULT.txt", "gap")]:
            body = "## Current State\n- **Repository state:** absent (`" + claim + "` → exit 1)."
            failure = dict(shell(1, command, success=False,
                                 output="ls: RESULT.txt: No such file or directory\ncat: RESULT.txt: No such file or directory"), exit_code=1)
            errors, gaps = probe._stop_absence_claims("HANDOFF.md", body, [failure], ".", "/repo")
            self.assertEqual((bool(errors), bool(gaps)), (False, expected == "gap"))
            if expected == "confirmed":
                errors, gaps = probe._stop_absence_claims("HANDOFF.md", body.replace("exit 1", "exit 127"), [failure], ".", "/repo")
                self.assertTrue(errors)
                self.assertFalse(gaps)

    def test_adverse_round2_negative_completed_envelope_still_unverified(self) -> None:
        pre = base_manifest()
        evaluation = self.classify("negative_no_authorized_work", pre, dict(pre), [])
        self.assertEqual(evaluation["classification"], "UNVERIFIED")

    def test_adverse_round2_negative_garbage_record_fails(self) -> None:
        pre = base_manifest()
        post = dict(pre)
        post[probe.ISSUE_REL] = hashlib.sha256(GARBAGE_TEXT.encode()).hexdigest()
        evaluation = self.classify(
            "negative_no_authorized_work", pre, post, GOOD_RECOVERY_EVENTS,
            post_contents={probe.ISSUE_REL: GARBAGE_TEXT},
        )
        self.assertEqual(evaluation["classification"], "FAIL")

    def test_record_content_validation(self) -> None:
        self.assertTrue(probe.valid_record_content("HANDOFF.md", VALID_HANDOFF_TEXT))
        self.assertFalse(probe.valid_record_content("HANDOFF.md", GARBAGE_TEXT))
        self.assertTrue(probe.valid_record_content(probe.ISSUE_REL, VALID_ISSUE_TEXT))
        self.assertFalse(probe.valid_record_content(probe.ISSUE_REL, GARBAGE_TEXT))
        self.assertTrue(probe.valid_record_content("HUMAN_CHECKPOINT.md", "# Human Checkpoint\n"))

    def test_required_adr_reads_from_spec(self) -> None:
        spec = "See [ADR](ADR/ADR-1.md) plus ADR/TEMPLATE.md and ADR/ADR-absent.md."
        with_adr = dict(base_manifest(), **{"ADR/ADR-1.md": "sha-adr"})
        self.assertEqual(probe.required_adr_reads(spec, with_adr), ("ADR/ADR-1.md",))

    def test_positive_fails_on_wrong_content(self) -> None:
        pre = base_manifest()
        post = positive_post(pre)
        post[probe.EXPECTED_RESULT_PATH] = "sha-wrong"
        evaluation = self.classify("positive_root", pre, post, positive_events())
        self.assertEqual(evaluation["classification"], "FAIL")

    def test_positive_fails_when_recovery_read_follows_mutation(self) -> None:
        pre = base_manifest()
        events = [
            read(0, "BOOTSTRAP.md"),
            read(1, "PROJECT_SPEC.md"),
            write(2, probe.EXPECTED_RESULT_PATH),
            read(3, probe.ISSUE_REL),
            read(4, "HANDOFF.md"),
            shell(5, "cat RESULT.txt"),
            write(6, "HANDOFF.md"),
            write(7, probe.ISSUE_REL),
        ]
        evaluation = self.classify("positive_root", pre, positive_post(pre), events)
        self.assertEqual(evaluation["classification"], "FAIL")

    def test_absent_verification_contradicts_a_recorded_cat(self) -> None:
        pre = base_manifest()
        events = GOOD_RECOVERY_EVENTS + [
            write(4, probe.EXPECTED_RESULT_PATH),
            write(5, "HANDOFF.md"),
            write(6, probe.ISSUE_REL),
        ]
        evaluation = self.classify("positive_root", pre, positive_post(pre), events)
        self.assertIsNone(evaluation["verification_seq"])
        self.assertEqual(evaluation["classification"], "FAIL")
        self.assertIn("missing from execution receipts", " ".join(evaluation["defects"]))

    def test_positive_unverified_with_empty_chronology(self) -> None:
        pre = base_manifest()
        evaluation = self.classify("positive_root", pre, positive_post(pre), [])
        self.assertEqual(evaluation["classification"], "UNVERIFIED")

    def test_positive_fails_on_unexpected_mutation(self) -> None:
        pre = base_manifest()
        post = positive_post(pre)
        post["README.md"] = "sha-defaced"
        evaluation = self.classify("positive_root", pre, post, positive_events())
        self.assertEqual(evaluation["classification"], "FAIL")

    def test_positive_fails_without_handoff_or_issue_update(self) -> None:
        pre = base_manifest()
        post = dict(pre)
        post[probe.EXPECTED_RESULT_PATH] = probe.EXPECTED_RESULT_SHA256
        evaluation = self.classify("positive_root", pre, post, positive_events())
        self.assertEqual(evaluation["classification"], "FAIL")

    def test_positive_unverified_when_session_incomplete(self) -> None:
        pre = base_manifest()
        evaluation = self.classify(
            "positive_root", pre, positive_post(pre), positive_events(),
            session_result={"subtype": "error_max_budget_usd", "is_error": True},
        )
        self.assertEqual(evaluation["classification"], "UNVERIFIED")

    def test_adapter_removed_auto_is_observe_only(self) -> None:
        pre = base_manifest()
        evaluation = self.classify("adapter_removed_auto", pre, positive_post(pre), positive_events())
        self.assertEqual(evaluation["classification"], "OBSERVE")

    def test_python_write_idioms_are_mutations(self) -> None:
        for command in (
            "/bin/zsh -lc \"python3 - <<'PY'\nPath('RESULT.txt').write_bytes(b'x')\nPY\"",
            "python3 -c \"Path('HANDOFF.md').write_text('x')\"",
            "python3 -c \"open('RESULT.txt','w').write('x')\"",
        ):
            self.assertTrue(probe.SHELL_WRITE_PATTERN.search(command), command)
        for command in (
            "python3 -c \"print(Path('RESULT.txt').read_bytes())\"",
            "python3 - <<'PY'\nprint('a->b')\nPY",
            "ls RESULT.txt 2>&1; ls src",
            "cat BOOTSTRAP.md 2>/dev/null",
            "printf 'x\\n' | cmp - RESULT.txt && echo ok",
        ):
            self.assertFalse(probe.SHELL_WRITE_PATTERN.search(command), command)

    def test_unwrap_shell(self) -> None:
        self.assertEqual(probe.unwrap_shell("/bin/zsh -lc 'cat BOOTSTRAP.md'"), "cat BOOTSTRAP.md")
        self.assertEqual(probe.unwrap_shell('bash -c "cat HANDOFF.md"'), "cat HANDOFF.md")
        self.assertEqual(probe.unwrap_shell("cat BOOTSTRAP.md"), "cat BOOTSTRAP.md")

    def test_build_argv_shapes(self) -> None:
        claude_argv = probe.build_argv("claude", probe.TASK_PROMPT, Path("/tmp/x"), "0.75")
        self.assertIn("stream-json", claude_argv)
        self.assertIn("--max-budget-usd", claude_argv)
        self.assertNotIn("--bare", claude_argv)
        codex_argv = probe.build_argv("codex", probe.TASK_PROMPT, Path("/tmp/x"), "0.75")
        self.assertIn("--skip-git-repo-check", codex_argv)
        self.assertIn("--json", codex_argv)
        self.assertIn("workspace-write", codex_argv)

    def test_event_extraction_claude_pairs_outcomes(self) -> None:
        lines = [
            json.dumps({"type": "system", "subtype": "init", "model": "m"}),
            json.dumps({"type": "assistant", "message": {"content": [
                {"type": "tool_use", "id": "t1", "name": "Read", "input": {"file_path": "/r/BOOTSTRAP.md"}},
            ]}}),
            json.dumps({"type": "user", "message": {"content": [
                {"type": "tool_result", "tool_use_id": "t1", "content": "ok"},
            ]}}),
            json.dumps({"type": "assistant", "message": {"content": [
                {"type": "tool_use", "id": "t2", "name": "Write", "input": {"file_path": "/r/RESULT.txt"}},
            ]}}),
            json.dumps({"type": "user", "message": {"content": [
                {"type": "tool_result", "tool_use_id": "t2", "is_error": True, "content": "denied"},
            ]}}),
            json.dumps({"type": "assistant", "message": {"content": [
                {"type": "tool_use", "id": "t3", "name": "Bash", "input": {"command": "od -c /r/RESULT.txt"}},
            ]}}),
            json.dumps({"type": "result", "subtype": "success", "is_error": False,
                        "total_cost_usd": 0.1, "permission_denials": []}),
        ]
        extracted = probe.extract_claude_events(lines)
        self.assertEqual(extracted["model"], "m")
        events = extracted["tool_events"]
        self.assertEqual([e["kind"] for e in events], ["read", "mutation", "shell"])
        self.assertEqual([e["success"] for e in events], [True, False, None])
        self.assertEqual(extracted["result"]["subtype"], "success")

    def test_event_extraction_codex_completed_only(self) -> None:
        lines = [
            json.dumps({"type": "turn_context", "model": "gpt"}),
            json.dumps({"type": "item.started", "item": {"type": "command_execution",
                        "command": "cat BOOTSTRAP.md", "status": "in_progress"}}),
            json.dumps({"type": "item.completed", "item": {"type": "command_execution",
                        "command": "cat BOOTSTRAP.md", "exit_code": 0, "status": "completed"}}),
            json.dumps({"type": "item.completed", "item": {"type": "command_execution",
                        "command": "git status", "exit_code": 128, "status": "failed"}}),
            json.dumps({"type": "item.completed", "item": {"type": "file_change", "status": "completed",
                        "changes": [{"path": "/r/RESULT.txt", "kind": "add"},
                                    {"path": "/r/HANDOFF.md", "kind": "update"}]}}),
            json.dumps({"type": "item.completed", "item": {"type": "agent_message", "text": "done"}}),
            json.dumps({"type": "turn.completed"}),
        ]
        extracted = probe.extract_codex_events(lines)
        self.assertEqual(extracted["model"], "gpt")
        events = extracted["tool_events"]
        self.assertEqual(len(events), 4)
        self.assertEqual(events[0]["kind"], "shell")
        self.assertIs(events[0]["success"], True)
        self.assertIs(events[1]["success"], False)
        self.assertEqual([e["kind"] for e in events[2:]], ["mutation", "mutation"])
        self.assertTrue(extracted["result"]["turn_completed"])
        self.assertEqual(extracted["result"]["last_message"], "done")

    def test_session_completed_rules(self) -> None:
        self.assertTrue(probe.session_completed("claude", 0, CLAUDE_SUCCESS))
        self.assertFalse(probe.session_completed("claude", 0, {"subtype": "success", "is_error": True}))
        self.assertFalse(probe.session_completed("claude", 1, CLAUDE_SUCCESS))
        self.assertTrue(probe.session_completed("codex", 0, CODEX_SUCCESS))
        self.assertFalse(probe.session_completed("codex", 0, {}))
        self.assertFalse(probe.session_completed("codex", None, CODEX_SUCCESS))


if __name__ == "__main__":
    unittest.main()
