import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple


REPOSITORY_ROOT = Path(__file__).resolve().parent.parent
PIPELINE = REPOSITORY_ROOT / "scripts" / "run_pipeline.py"
SCRIPTS = REPOSITORY_ROOT / "scripts"
SOURCE_PROTOCOL = REPOSITORY_ROOT / "protocol"
SOURCE_HANDOFF = REPOSITORY_ROOT / "HANDOFF.md"
sys.path.insert(0, str(SCRIPTS))
import run_pipeline as pipeline  # noqa: E402


INTERVENING_ISSUE = "ISSUES/ISSUE-20260814T030050Z-intervening-authority.md"


class PipelineRepository:
    def __init__(self, milestone_count: int = 1, failing_check: bool = False) -> None:
        self.temporary = tempfile.TemporaryDirectory(prefix="aep pipeline ")
        self.root = Path(self.temporary.name) / "repository with spaces"
        self.root.mkdir()
        shutil.copytree(str(SOURCE_PROTOCOL), str(self.root / "protocol"))
        shutil.copy2(str(SOURCE_HANDOFF), str(self.root / "HANDOFF.md"))
        (self.root / "ISSUES").mkdir()
        (self.root / "EVIDENCE").mkdir()
        (self.root / "work").mkdir()
        self.milestones = [self._milestone(index + 1, failing_check and index == 0) for index in range(milestone_count)]
        self._write_spec("ACCEPTED")
        for milestone in self.milestones:
            self._write_issue(milestone)
        self._write_blocker()
        self.git("init", "-b", "main")
        self.git("config", "user.name", "Pipeline Test")
        self.git("config", "user.email", "pipeline@example.invalid")
        self.commit("fixture baseline")

    def cleanup(self) -> None:
        self.temporary.cleanup()

    def _milestone(self, order: int, failing_check: bool) -> Dict[str, Any]:
        milestone_id = "MILESTONE-20260814T03000{}Z-fixture-{}".format(order, order)
        depends = [] if order == 1 else ["MILESTONE-20260814T03000{}Z-fixture-{}".format(order - 1, order - 1)]
        command = "raise SystemExit(7)" if failing_check else "raise SystemExit(0)"
        return {
            "id": milestone_id,
            "order": order,
            "title": "Fixture milestone {}".format(order),
            "issue": "ISSUES/ISSUE-20260814T03000{}Z-fixture-{}.md".format(order, order),
            "depends_on": depends,
            "scope": ["Exercise fixture milestone {}".format(order)],
            "allowed_paths": [
                "ISSUES/ISSUE-20260814T03000{}Z-fixture-{}.md".format(order, order),
                "EVIDENCE/",
                "work/",
            ],
            "acceptance_checks": [
                {
                    "id": "fixture-check",
                    "argv": [sys.executable, "-c", command],
                    "timeout_seconds": 10,
                }
            ],
            "review": "INDEPENDENT",
        }

    def _write_spec(self, status: str) -> None:
        contract = {"schema": pipeline.CONTRACT_SCHEMA, "milestones": self.milestones}
        text = """# Fixture specification

# Specification status

- **Status:** `{status}`

# Authorized milestones

{begin}
```json
{contract}
```
{end}
""".format(
            status=status,
            begin=pipeline.CONTRACT_BEGIN,
            contract=json.dumps(contract, indent=2),
            end=pipeline.CONTRACT_END,
        )
        (self.root / "PROJECT_SPEC.md").write_text(text, encoding="utf-8")

    def _initial_state(self, milestone: Dict[str, Any]) -> Dict[str, Any]:
        return {
            "schema": pipeline.STATE_SCHEMA,
            "milestone_id": milestone["id"],
            "authority_digest": pipeline._canonical_digest(milestone),
            "state": "AUTHORIZED",
            "attempt": 0,
            "implementor": None,
            "base_revision": None,
            "target_revision": None,
            "verification_evidence": [],
            "review_references": [],
            "events": [
                {
                    "sequence": 1,
                    "utc": "2026-08-14T03:00:00Z",
                    "actor": "human:fixture-owner",
                    "from": None,
                    "to": "AUTHORIZED",
                    "reason": "Accepted fixture specification.",
                }
            ],
        }

    def _write_issue(self, milestone: Dict[str, Any]) -> None:
        state = self._initial_state(milestone)
        issue_id = Path(milestone["issue"]).stem
        text = """# Fixture issue

## Metadata

- **ID:** `{issue_id}`
- **Title:** `Fixture`
- **Status:** `INVESTIGATING`
- **Severity:** `MEDIUM`
- **Owner:** `UNASSIGNED`
- **Authority:** `HUMAN`
- **Review:** `INDEPENDENT`
- **Created UTC:** `2026-08-14T03:00:00Z`
- **Updated UTC:** `2026-08-14T03:00:00Z`
- **Requirements:** `PROJECT_SPEC.md`
- **ADRs:** `NONE`
- **Evidence:** `NONE YET`
- **Milestone:** `{milestone_id}`

## Problem

Fixture.

## Verification

No verification yet.

## Pipeline state

{state_begin}
```json
{state}
```
{state_end}

## Self-review

- **Outcome:** `NOT_APPLICABLE`

## Independent review rounds

- **Required:** `YES`

No independent review round has been recorded.

## Blocker

- **Blocked from:** `NOT BLOCKED`
- **Blocker:** `NONE`
- **Unblock owner:** `NONE`
- **Unblock condition:** `NONE`

## Activity history

| UTC time | Participant | From | To | Action, evidence, and reason |
|---|---|---|---|---|
| `2026-08-14T03:00:00Z` | `human:fixture-owner` | `NONE` | `AUTHORIZED` | Accepted fixture. |

## Closure checklist

- [x] Expected behavior is authoritative.
- [x] Change is recorded.
- [x] Verification is linked.
- [x] Independent review is approved.
- [x] Authority is recorded.
""".format(
            issue_id=issue_id,
            milestone_id=milestone["id"],
            state_begin=pipeline.STATE_BEGIN,
            state=json.dumps(state, indent=2),
            state_end=pipeline.STATE_END,
        )
        (self.root / milestone["issue"]).write_text(text, encoding="utf-8")

    def _write_blocker(self) -> None:
        text = """# Human blocker

## Metadata

- **ID:** `ISSUE-20260814T030099Z-human-blocker`
- **Status:** `BLOCKED`
- **Authority:** `HUMAN`

## Blocker

- **Blocked from:** `OPEN`
- **Blocker:** `Owner decision missing`
- **Unblock owner:** `Human technical owner`
- **Unblock condition:** `Owner records the required product decision in PROJECT_SPEC.md.`
"""
        (self.root / "ISSUES" / "ISSUE-20260814T030099Z-human-blocker.md").write_text(text, encoding="utf-8")

    def run(self, *arguments: str) -> subprocess.CompletedProcess:
        environment = os.environ.copy()
        environment["PYTHONDONTWRITEBYTECODE"] = "1"
        return subprocess.run(
            [sys.executable, str(PIPELINE)] + list(arguments) + ["--root", str(self.root)],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            check=False,
            env=environment,
        )

    def git(self, *arguments: str) -> str:
        result = subprocess.run(
            ["git"] + list(arguments), cwd=str(self.root), stdout=subprocess.PIPE,
            stderr=subprocess.PIPE, text=True, check=False,
        )
        if result.returncode != 0:
            raise AssertionError(result.stdout + result.stderr)
        return result.stdout.strip()

    def commit(self, message: str) -> str:
        self.git("add", "--all")
        self.git("commit", "-m", message)
        return self.git("rev-parse", "HEAD")

    def issue_path(self, index: int = 0) -> Path:
        return self.root / self.milestones[index]["issue"]

    def configure_check(self, argv: List[str], timeout_seconds: int = 10) -> None:
        self.milestones[0]["acceptance_checks"][0]["argv"] = argv
        self.milestones[0]["acceptance_checks"][0]["timeout_seconds"] = timeout_seconds
        self._write_spec("ACCEPTED")
        self._write_issue(self.milestones[0])
        self.commit("configure acceptance check")

    def failure_evidence(self) -> Dict[str, Any]:
        records = list((self.root / "EVIDENCE").glob("*.json"))
        if len(records) != 1:
            raise AssertionError("expected one evidence record, found {}".format(len(records)))
        return json.loads(records[0].read_text(encoding="utf-8"))

    def state(self, index: int = 0) -> Dict[str, Any]:
        text = self.issue_path(index).read_text(encoding="utf-8")
        return pipeline._extract_json_block(text, pipeline.STATE_BEGIN, pipeline.STATE_END, self.milestones[index]["issue"])

    def begin(self, index: int = 0, actor: str = "agent:implementor") -> None:
        milestone_id = self.milestones[index]["id"]
        result = self.run("transition", "--milestone", milestone_id, "--actor", actor, "--to", "READY")
        if result.returncode != 0:
            raise AssertionError(result.stdout + result.stderr)
        self.commit("ready")
        result = self.run("transition", "--milestone", milestone_id, "--actor", actor, "--to", "IN_PROGRESS")
        if result.returncode != 0:
            raise AssertionError(result.stdout + result.stderr)

    def make_target(self, index: int = 0, value: str = "implementation\n") -> str:
        (self.root / "work" / "milestone-{}.txt".format(index + 1)).write_text(value, encoding="utf-8")
        return self.commit("implementation target")

    def submit(self, target: str, index: int = 0, actor: str = "agent:implementor") -> subprocess.CompletedProcess:
        return self.run(
            "transition", "--milestone", self.milestones[index]["id"],
            "--actor", actor, "--to", "AWAITING_PEER_REVIEW", "--target", target,
        )

    def add_review(
        self,
        target: str,
        disposition: str,
        material: int,
        index: int = 0,
        reviewer: str = "agent:reviewer",
        utc: str = "2026-08-14T03:30:00Z",
    ) -> None:
        path = self.issue_path(index)
        text = path.read_text(encoding="utf-8")
        round_text = """
### {utc} — {reviewer}

- **Reviewed target:** `{target}`
- **Open material findings:** `{material}`
- **Scope:** `Fixture target`
- **Commands or procedures:** `Fixture review`
- **Specification compliance:** `Checked`
- **Correctness and regression findings:** `NONE`
- **Architecture and complexity findings:** `NONE`
- **Material findings and resolution conditions:** `NONE or fixture`
- **Limitations:** `Fixture only`
- **Residual risks:** `NONE`
- **Evidence:** `Inline fixture`
- **Disposition:** `{disposition}`
- **Prior-round resolution:** `FIRST ROUND or resolved`

""".format(utc=utc, reviewer=reviewer, target=target, material=material, disposition=disposition)
        text = text.replace("\n## Blocker", "\n" + round_text + "## Blocker", 1)
        path.write_text(text, encoding="utf-8")

    def write_intervening_issue(
        self,
        path: str = INTERVENING_ISSUE,
        authority: str = "HUMAN",
        review: str = "INDEPENDENT",
        status: str = "OPEN",
        unblock: str = "SATISFIED - owner decision recorded in this issue",
        decision: bool = True,
        decision_state: str = "EFFECTIVE",
        decision_scope: Any = None,
        decision_id: str = "DECISION-20260814T031000Z-fixture-intervening",
        decided_utc: str = "2026-08-14T03:10:00Z",
        decision_recorded: Any = None,
    ) -> None:
        if decision_scope is None:
            decision_scope = [] if review == "SELF" else ["OTHER/amendment.md", "OTHER/renamed.md"]
        decision_block = {
            "schema": pipeline.DECISION_BLOCK_SCHEMA,
            "decision_id": decision_id,
            "authority": "HUMAN",
            "state": decision_state,
            "scope": decision_scope,
            "unblock": "SATISFIED",
            "decided_utc": decided_utc,
            "decided_by": "human:fixture-owner",
            "recorded_commit": decision_recorded,
        }
        decision_section = """
## Investigation and decision

### Owner decision recorded {utc}

human:fixture-owner approved this separate authority record.

{begin}
```json
{block}
```
{end}
""".format(
            utc=decided_utc,
            begin=pipeline.DECISION_BLOCK_BEGIN,
            block=json.dumps(decision_block, indent=2),
            end=pipeline.DECISION_BLOCK_END,
        ) if decision else ""
        text = """# Intervening authority record

## Metadata

- **ID:** `ISSUE-20260814T030050Z-intervening-authority`
- **Status:** `{status}`
- **Authority:** `{authority}`
- **Review:** `{review}`
{decision}
## Independent review rounds

- **Required:** `YES`

## Blocker

- **Blocked from:** `NOT BLOCKED`
- **Blocker:** `NONE`
- **Unblock owner:** `human:fixture-owner`
- **Unblock condition:** `{unblock}`
""".format(status=status, authority=authority, review=review, unblock=unblock, decision=decision_section)
        (self.root / path).write_text(text, encoding="utf-8")

    def add_intervening_review(
        self,
        target: str,
        disposition: str = "APPROVED",
        material: int = 0,
        reviewer: str = "agent:intervening-reviewer",
        utc: str = "2026-08-14T03:25:00Z",
        path: str = INTERVENING_ISSUE,
        scope: Any = None,
        round_id: Any = None,
        recorded: Any = None,
    ) -> None:
        if scope is None:
            scope = ["OTHER/amendment.md", "OTHER/renamed.md"]
        if round_id is None:
            round_id = "ROUND-{}-{}".format(utc.replace(":", "").replace("-", ""), reviewer)
        issue_path = self.root / path
        text = issue_path.read_text(encoding="utf-8")
        # The machine-readable block always reflects the latest round; prose
        # retains earlier rounds as history.
        begins, _ends = pipeline._structured_block_region(text, pipeline.REVIEW_BLOCK_BEGIN, pipeline.REVIEW_BLOCK_END)
        if begins:
            start = max(text.rfind("\n", 0, begins[0]), 0)
            finish = text.index(pipeline.REVIEW_BLOCK_END, begins[0]) + len(pipeline.REVIEW_BLOCK_END)
            text = text[:start] + text[finish:]
        review_block = {
            "schema": pipeline.REVIEW_BLOCK_SCHEMA,
            "round_id": round_id,
            "round_utc": utc,
            "reviewer": reviewer,
            "target": target,
            "disposition": disposition,
            "open_material_findings": material,
            "scope": scope,
            "recorded_commit": recorded,
        }
        round_text = """
### {utc} — {reviewer}

- **Reviewed immutable state:** `{target}` (fixture intervening amendment).
- **Open material findings:** **{material}**.
- **Disposition:** **{disposition}**.

{begin}
```json
{block}
```
{end}

""".format(
            utc=utc, reviewer=reviewer, target=target, material=material, disposition=disposition,
            begin=pipeline.REVIEW_BLOCK_BEGIN, block=json.dumps(review_block, indent=2),
            end=pipeline.REVIEW_BLOCK_END,
        )
        text = text.replace("\n## Blocker", "\n" + round_text + "## Blocker", 1)
        issue_path.write_text(text, encoding="utf-8")

    def record_fixture_attribution(self, base: str, tip: str, paths: Sequence[str]) -> Path:
        """Model a positive test review only for the explicitly listed fixture bytes."""
        text = (self.root / INTERVENING_ISSUE).read_text()
        decision = pipeline._parse_authority_decision(text, INTERVENING_ISSUE)
        review = pipeline._parse_review_round_block(text, INTERVENING_ISSUE)
        effects = []
        for commit in self.git("rev-list", base + ".." + tip).splitlines():
            for parent in self.git("show", "-s", "--format=%P", commit).split():
                for path in paths:
                    before = self.git("ls-tree", parent, "--", path)
                    after = self.git("ls-tree", commit, "--", path)
                    if before == after:
                        continue
                    old_mode, _, old_blob = before.split()[:3] if before else ("000000", "", "0" * 40)
                    new_mode, _, new_blob = after.split()[:3] if after else ("000000", "", "0" * 40)
                    for blob in (old_blob, new_blob):
                        if blob != "0" * 40:
                            content = self.git("cat-file", "blob", blob)
                            assert content in {"separately authorized", "substantive bytes for OTHER/amendment.md"}, content
                    effects.append(dict(parent=parent, commit=commit, path=path, old_blob=old_blob,
                                        new_blob=new_blob, old_mode=old_mode, new_mode=new_mode,
                                        change="A" if not before else "D" if not after else "M",
                                        basis="Fixture reviewer checked the exact authorized text and filename."))
        def anchor(block, identity):
            return block["recorded_commit"] or self.git(
                "log", "--reverse", "--format=%H", "-S" + block[identity], "--", INTERVENING_ISSUE
            ).splitlines()[0]
        proof = dict(schema="aep-change-attribution/v1", issue=INTERVENING_ISSUE, source=tip,
                     decision_id=decision["decision_id"], decision_anchor=anchor(decision, "decision_id"),
                     round_id=review["round_id"], review_anchor=anchor(review, "round_id"),
                     target=review["target"], reviewer="agent:fixture-attribution-reviewer",
                     contributors=["agent:fixture-amendment-implementer"],
                     recorded_utc=pipeline.dt.datetime.now(pipeline.dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
                     basis="Synthetic control: separate fixture participants approved this exact change.", effects=effects)
        destination = self.root / "EVIDENCE" / (Path(INTERVENING_ISSUE).stem + "-attribution.json")
        destination.write_text(json.dumps(proof))
        return destination

    def add_registry(self, entries: Any, index: int = 0, schema: str = pipeline.INTERVENING_SCHEMA) -> None:
        block = {"schema": schema, "entries": entries}
        path = self.issue_path(index)
        text = path.read_text(encoding="utf-8")
        registry = (
            pipeline.INTERVENING_BEGIN + "\n```json\n" + json.dumps(block, indent=2) + "\n```\n" + pipeline.INTERVENING_END
        )
        text = text.replace("\n## Self-review", "\n## Intervening authority\n\n" + registry + "\n\n## Self-review", 1)
        path.write_text(text, encoding="utf-8")


class AuthorizedMilestonePipelineTests(unittest.TestCase):
    def fixture(self, *arguments: Any, **keywords: Any) -> PipelineRepository:
        fixture = PipelineRepository(*arguments, **keywords)
        self.addCleanup(fixture.cleanup)
        return fixture

    @staticmethod
    def snapshot(root: Path) -> Dict[str, str]:
        result: Dict[str, str] = {}
        for path in sorted(root.rglob("*")):
            if ".git" in path.relative_to(root).parts or not path.is_file():
                continue
            result[path.relative_to(root).as_posix()] = hashlib.sha256(path.read_bytes()).hexdigest()
        return result

    def test_status_is_deterministic_read_only_and_machine_readable(self) -> None:
        fixture = self.fixture()
        before = self.snapshot(fixture.root)
        first = fixture.run("status", "--json")
        second = fixture.run("status", "--json")
        self.assertEqual(first.returncode, 0, first.stderr)
        self.assertEqual((first.stdout, first.stderr), (second.stdout, second.stderr))
        payload = json.loads(first.stdout)
        self.assertEqual(payload["schema"], pipeline.STATUS_SCHEMA)
        self.assertEqual(payload["selected_milestone"], fixture.milestones[0]["id"])
        self.assertEqual(before, self.snapshot(fixture.root))

    def test_draft_specification_is_not_authority_and_does_not_mutate(self) -> None:
        fixture = self.fixture()
        fixture._write_spec("DRAFT")
        before = self.snapshot(fixture.root)
        result = fixture.run("status")
        self.assertEqual(result.returncode, 1)
        self.assertIn("AEP-PIPE-AUTH", result.stderr)
        self.assertEqual(before, self.snapshot(fixture.root))

    def test_malformed_duplicate_and_unsupported_contracts_fail_closed(self) -> None:
        mutations = []

        def duplicate_key(fixture: PipelineRepository) -> None:
            path = fixture.root / "PROJECT_SPEC.md"
            text = path.read_text(encoding="utf-8")
            text = text.replace('"schema": "aep-authorized-milestones/v1",', '"schema": "aep-authorized-milestones/v1",\n  "schema": "aep-authorized-milestones/v1",', 1)
            path.write_text(text, encoding="utf-8")

        def duplicate_marker(fixture: PipelineRepository) -> None:
            path = fixture.root / "PROJECT_SPEC.md"
            path.write_text(path.read_text(encoding="utf-8") + pipeline.CONTRACT_BEGIN + "\n", encoding="utf-8")

        def unsupported_schema(fixture: PipelineRepository) -> None:
            path = fixture.root / "PROJECT_SPEC.md"
            path.write_text(path.read_text(encoding="utf-8").replace(pipeline.CONTRACT_SCHEMA, "aep-authorized-milestones/v2"), encoding="utf-8")

        def duplicate_milestone(fixture: PipelineRepository) -> None:
            duplicate = json.loads(json.dumps(fixture.milestones[0]))
            duplicate["issue"] = "ISSUES/ISSUE-20260814T030098Z-duplicate.md"
            duplicate["order"] = 2
            fixture.milestones.append(duplicate)
            fixture._write_spec("ACCEPTED")

        mutations.extend([duplicate_key, duplicate_marker, unsupported_schema, duplicate_milestone])
        for mutate in mutations:
            with self.subTest(mutation=mutate.__name__):
                fixture = PipelineRepository()
                try:
                    mutate(fixture)
                    before = self.snapshot(fixture.root)
                    result = fixture.run("status")
                    self.assertEqual(result.returncode, 2, result.stderr)
                    self.assertIn("AEP-PIPE-SCHEMA", result.stderr)
                    self.assertEqual(before, self.snapshot(fixture.root))
                finally:
                    fixture.cleanup()

    def test_contract_rejects_path_escape_dependency_order_and_digest_drift(self) -> None:
        cases = ("path", "dependency", "digest")
        for case in cases:
            with self.subTest(case=case):
                fixture = PipelineRepository(milestone_count=2)
                try:
                    if case == "path":
                        fixture.milestones[0]["allowed_paths"].append("../escape")
                        fixture._write_spec("ACCEPTED")
                    elif case == "dependency":
                        fixture.milestones[0]["depends_on"] = [fixture.milestones[1]["id"]]
                        fixture._write_spec("ACCEPTED")
                    else:
                        path = fixture.issue_path()
                        text = path.read_text(encoding="utf-8").replace(
                            pipeline._canonical_digest(fixture.milestones[0]), "0" * 64, 1
                        )
                        path.write_text(text, encoding="utf-8")
                    result = fixture.run("status")
                    self.assertNotEqual(result.returncode, 0)
                    self.assertIn("AEP-PIPE-", result.stderr)
                finally:
                    fixture.cleanup()

    def test_structural_validator_is_reused(self) -> None:
        fixture = self.fixture()
        (fixture.root / "protocol" / "EXAMPLE.md").unlink()
        result = fixture.run("status")
        self.assertEqual(result.returncode, 1)
        self.assertIn("AEP-PIPE-STRUCTURE", result.stderr)
        self.assertIn("AEP-PKG-001", result.stderr)

    def test_full_lifecycle_accepts_reviewed_target(self) -> None:
        fixture = self.fixture()
        fixture.begin()
        target = fixture.make_target()
        submitted = fixture.submit(target)
        self.assertEqual(submitted.returncode, 0, submitted.stderr)
        state = fixture.state()
        self.assertEqual(state["state"], "AWAITING_PEER_REVIEW")
        self.assertEqual(state["target_revision"], target)
        self.assertEqual(len(state["verification_evidence"]), 1)
        evidence = fixture.root / state["verification_evidence"][0]
        self.assertEqual(json.loads(evidence.read_text(encoding="utf-8"))["result"], "PASS")
        fixture.commit("review handoff")
        fixture.add_review(target, "APPROVED", 0)
        fixture.commit("independent review")
        accepted = fixture.run(
            "transition", "--milestone", fixture.milestones[0]["id"],
            "--actor", "agent:coordinator", "--to", "ACCEPTED",
        )
        self.assertEqual(accepted.returncode, 0, accepted.stderr)
        self.assertEqual(fixture.state()["state"], "ACCEPTED")

    def test_material_findings_drive_fix_and_rereview(self) -> None:
        fixture = self.fixture()
        fixture.begin()
        first_target = fixture.make_target()
        self.assertEqual(fixture.submit(first_target).returncode, 0)
        fixture.commit("first handoff")
        fixture.add_review(first_target, "CHANGES_REQUIRED", 1)
        fixture.commit("first review")
        changes = fixture.run(
            "transition", "--milestone", fixture.milestones[0]["id"],
            "--actor", "agent:coordinator", "--to", "CHANGES_REQUIRED",
        )
        self.assertEqual(changes.returncode, 0, changes.stderr)
        fixture.commit("changes required")
        resumed = fixture.run(
            "transition", "--milestone", fixture.milestones[0]["id"],
            "--actor", "agent:implementor", "--to", "IN_PROGRESS",
        )
        self.assertEqual(resumed.returncode, 0, resumed.stderr)
        second_target = fixture.make_target(value="fixed\n")
        self.assertNotEqual(first_target, second_target)
        self.assertEqual(fixture.submit(second_target).returncode, 0)
        fixture.commit("second handoff")
        fixture.add_review(second_target, "APPROVED", 0, utc="2026-08-14T03:40:00Z")
        fixture.commit("second review")
        accepted = fixture.run(
            "transition", "--milestone", fixture.milestones[0]["id"],
            "--actor", "agent:coordinator", "--to", "ACCEPTED",
        )
        self.assertEqual(accepted.returncode, 0, accepted.stderr)
        state = fixture.state()
        self.assertEqual(state["state"], "ACCEPTED")
        self.assertEqual(state["attempt"], 2)
        self.assertEqual(len(state["verification_evidence"]), 2)
        self.assertEqual(len(state["review_references"]), 2)

    def test_second_authorized_milestone_selected_after_acceptance(self) -> None:
        fixture = self.fixture(milestone_count=2)
        fixture.begin()
        target = fixture.make_target()
        self.assertEqual(fixture.submit(target).returncode, 0)
        fixture.commit("handoff")
        fixture.add_review(target, "APPROVED", 0)
        fixture.commit("review")
        result = fixture.run(
            "transition", "--milestone", fixture.milestones[0]["id"],
            "--actor", "agent:coordinator", "--to", "ACCEPTED",
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        status = fixture.run("status", "--json")
        self.assertEqual(status.returncode, 0, status.stderr)
        self.assertEqual(json.loads(status.stdout)["selected_milestone"], fixture.milestones[1]["id"])

    def test_out_of_scope_target_is_rejected_without_evidence(self) -> None:
        fixture = self.fixture()
        fixture.begin()
        (fixture.root / "outside.txt").write_text("not authorized\n", encoding="utf-8")
        target = fixture.commit("out of scope")
        before = fixture.issue_path().read_bytes()
        result = fixture.submit(target)
        self.assertEqual(result.returncode, 1)
        self.assertIn("AEP-PIPE-SCOPE", result.stderr)
        self.assertEqual(before, fixture.issue_path().read_bytes())
        self.assertEqual(list((fixture.root / "EVIDENCE").iterdir()), [])

    def intervening_fixture(self, **issue_keywords: Any) -> Tuple[PipelineRepository, str, str, str]:
        fixture = self.fixture()
        fixture.begin()
        base = fixture.git("rev-parse", "HEAD")
        fixture.write_intervening_issue(**issue_keywords)
        (fixture.root / "OTHER").mkdir(exist_ok=True)
        (fixture.root / "OTHER" / "amendment.md").write_text("separately authorized\n", encoding="utf-8")
        reviewed = fixture.commit("separately authorized intervening amendment")
        fixture.add_intervening_review(reviewed)
        tip = fixture.commit("intervening review persistence")
        return fixture, base, reviewed, tip

    @staticmethod
    def registry_entry(
        base: str,
        tip: str,
        issue: str = INTERVENING_ISSUE,
        paths: Sequence[str] = ("OTHER/amendment.md",),
    ) -> Dict[str, Any]:
        return {
            "issue": issue,
            "from": base,
            "to": tip,
            "paths": list(paths),
            "recorded_utc": "2026-08-14T03:20:00Z",
            "recorded_by": "agent:coordinator",
        }

    def test_canonical_self_inspects_rejection_on_merged_preapproval_fork(self) -> None:
        for rejected in (False, True):
            with self.subTest(rejected=rejected):
                fixture = self.fixture()
                (fixture.root / "EVIDENCE" / "retain.md").write_text("fixture evidence")
                fixture.commit("track initial evidence directory")
                fixture.begin()
                base = fixture.commit("record running attempt before branching")
                fixture.git("branch", "parallel", base)
                fixture.write_intervening_issue(review="SELF")
                approval = fixture.commit("owner approves the record")
                fixture.write_intervening_issue(review="SELF", decision_recorded=approval)
                fixture.commit("reference original approval")
                fixture.git("switch", "parallel")
                if rejected:
                    fixture.write_intervening_issue(review="SELF", decision_recorded=approval, decision_state="REJECTED")
                else:
                    (fixture.root / "EVIDENCE" / "parallel.md").write_text("unrelated evidence")
                fixture.commit("record a parallel decision or unrelated evidence")
                fixture.git("switch", "main")
                fixture.git("merge", "--no-ff", "-s", "ours", "parallel", "-m", "retain positive endpoint")
                fixture.add_registry([self.registry_entry(base, fixture.git("rev-parse", "HEAD"), paths=[])])
                target = fixture.make_target()
                before = fixture.state()
                result = fixture.submit(target)
                if rejected:
                    self.assertIn("authority-decision fields changed", result.stderr)
                    self.assertEqual(fixture.state(), before)
                    self.assertEqual(fixture.git("status", "--porcelain"), "")
                else:
                    self.assertEqual(result.returncode, 0, result.stderr)

    def test_successive_requirement_effects_have_unique_owners(self) -> None:
        fixture = self.fixture()
        spec = fixture.root / "PROJECT_SPEC.md"
        spec.write_text(spec.read_text().replace("# Specification status\n", "# Specification status\n\n- **Human technical owner:** `fixture-owner`\n")
                        + "\n- **EDIT-001 — Spelling:** Correct the two misspellings in NOTES.\n")
        notes = fixture.root / "NOTES"
        notes.write_text("teh alpah\n")
        grant = fixture.commit("owner accepts the bounded spelling requirement")
        fixture.begin()
        entries = []
        proofs = []
        for number, value in enumerate(("the alpah\n", "the alpha\n")):
            base = fixture.git("rev-parse", "HEAD")
            issue = "ISSUES/ISSUE-20260814T03100{}Z-spelling.md".format(number)
            record = fixture.root / issue
            record.write_text("# Spelling repair\n\n## Metadata\n\n"
                              "- **ID:** `" + record.stem + "`\n- **Status:** `OPEN`\n"
                              "- **Authority:** `AGENT`\n- **Review:** `INDEPENDENT`\n"
                              "- **Requirements:** EDIT-001\n\n## Independent review rounds\n")
            notes.write_text(value)
            reviewed = fixture.commit("correct an explicitly authorized spelling")
            record.write_text(record.read_text().replace("`OPEN`", "`CLOSED`")
                              + "\n### 2026-08-14T03:30:00Z — agent:peer\n\n"
                              + "- **Reviewed target:** `" + reviewed + "`\n"
                              + "- **Open material findings:** `0`\n- **Disposition:** `APPROVED`\n")
            tip = fixture.commit("record independent acceptance")
            entry = dict(self.registry_entry(base, tip, issue, ["NOTES", issue]), assessment="accepted-requirement/v1")
            entries.append(entry)
            effects = pipeline._git_effects(fixture.root, {issue: [reviewed, tip], "NOTES": [reviewed]})
            proof = dict(schema="aep-requirement-effects/v1", issue=issue, authority="AGENT",
                         source=tip, review_target=reviewed, owner_decision=None, reviewer="agent:assessor",
                         contributors=["agent:spelling"], recorded_utc=pipeline._utc_now(),
                         basis="Fixture approvals cover the two identified spelling corrections.",
                         grants={"spelling": {"anchor": grant, "requirement": "EDIT-001",
                                              "quote": "Correct the two misspellings in NOTES."}},
                         effects=[dict(zip(pipeline.EFFECT_FIELDS, effect), grant="spelling",
                                       basis="Reviewed one spelling edit and its issue record.") for effect in effects])
            proof.update({"from": base, "to": tip})
            path = fixture.root / "EVIDENCE" / (record.stem + "-requirement-effects.json")
            path.write_text(json.dumps(proof))
            proofs.append(path)
        fixture.add_registry(entries)
        target = fixture.make_target()
        for path in proofs:
            with self.subTest(missing=path.name):
                saved = path.read_bytes()
                path.unlink()
                refused = fixture.commit("remove a necessary assessment")
                before = fixture.issue_path().read_bytes()
                result = fixture.submit(refused)
                self.assertIn("missing independent", result.stderr)
                self.assertEqual(before, fixture.issue_path().read_bytes())
                path.write_bytes(saved)
                target = fixture.commit("restore authentic fixture assessment")
        result = fixture.submit(target)
        self.assertEqual(result.returncode, 0, result.stderr)
        evidence = json.loads((fixture.root / fixture.state()["verification_evidence"][-1]).read_text())
        note = next(x for x in evidence["scope_exclusions"] if x["path"] == "NOTES")
        self.assertEqual(len(note["effects"]), 2)
        self.assertEqual({x["covering_index"] for x in note["effects"]}, {0, 1})

    def test_intervening_authority_excludes_verified_independent_range(self) -> None:
        fixture, base, reviewed, tip = self.intervening_fixture()
        fixture.record_fixture_attribution(base, tip, ["OTHER/amendment.md"])
        fixture.add_registry([self.registry_entry(base, tip)])
        target = fixture.make_target()
        result = fixture.submit(target)
        self.assertEqual(result.returncode, 0, result.stderr)
        state = fixture.state()
        self.assertEqual(state["state"], "AWAITING_PEER_REVIEW")
        evidence = json.loads((fixture.root / state["verification_evidence"][0]).read_text(encoding="utf-8"))
        exclusions = {item["path"]: item for item in evidence["scope_exclusions"]}
        self.assertEqual(sorted(exclusions), [INTERVENING_ISSUE, "OTHER/amendment.md"])
        expected_covering = [{"issue": INTERVENING_ISSUE, "from": base, "to": tip, "review": "INDEPENDENT"}]
        amendment = exclusions["OTHER/amendment.md"]
        self.assertEqual(amendment["touching_commits"], [reviewed])
        self.assertEqual(amendment["covering"], expected_covering)
        record = exclusions[INTERVENING_ISSUE]
        self.assertEqual(record["touching_commits"], sorted([reviewed, tip]))
        self.assertEqual(record["covering"], expected_covering)

    def test_intervening_self_entry_excludes_only_its_own_issue_file(self) -> None:
        fixture = self.fixture()
        fixture.begin()
        base = fixture.git("rev-parse", "HEAD")
        fixture.write_intervening_issue(review="SELF")
        tip = fixture.commit("human authority record")
        fixture.add_registry([self.registry_entry(base, tip, paths=[])])
        target = fixture.make_target()
        result = fixture.submit(target)
        self.assertEqual(result.returncode, 0, result.stderr)
        state = fixture.state()
        evidence = json.loads((fixture.root / state["verification_evidence"][0]).read_text(encoding="utf-8"))
        self.assertEqual([item["path"] for item in evidence["scope_exclusions"]], [INTERVENING_ISSUE])

    def test_intervening_self_entry_cannot_exclude_substantive_paths(self) -> None:
        fixture = self.fixture()
        fixture.begin()
        base = fixture.git("rev-parse", "HEAD")
        fixture.write_intervening_issue(review="SELF")
        (fixture.root / "OTHER").mkdir()
        (fixture.root / "OTHER" / "smuggle.md").write_text("not reviewable\n", encoding="utf-8")
        tip = fixture.commit("self record with substantive change")
        fixture.add_registry([self.registry_entry(base, tip, paths=[])])
        target = fixture.make_target()
        before = fixture.issue_path().read_bytes()
        result = fixture.submit(target)
        self.assertEqual(result.returncode, 1)
        self.assertIn("AEP-PIPE-SCOPE", result.stderr)
        self.assertIn("OTHER/smuggle.md", result.stderr)
        self.assertNotIn(INTERVENING_ISSUE, result.stderr)
        self.assertEqual(before, fixture.issue_path().read_bytes())
        self.assertEqual(list((fixture.root / "EVIDENCE").iterdir()), [])

    def test_intervening_authority_requires_human_authority_and_owner_decision(self) -> None:
        cases = (
            ("foreign_authority", {"authority": "AGENT"}, ("OTHER/amendment.md",)),
            ("unsupported_review_class", {"review": "NONE"}, ("OTHER/amendment.md",)),
            ("blocked_independent_record", {"status": "BLOCKED"}, ("OTHER/amendment.md",)),
            ("blocked_self_record", {"review": "SELF", "status": "BLOCKED"}, ()),
            ("pending_unblock", {"review": "SELF", "unblock": "PENDING"}, ()),
            ("self_without_decision", {"review": "SELF", "decision": False}, ()),
            ("self_declares_substantive", {"review": "SELF"}, ("OTHER/amendment.md",)),
        )
        for name, keywords, paths in cases:
            with self.subTest(case=name):
                fixture, base, _reviewed, tip = self.intervening_fixture(**keywords)
                fixture.add_registry([self.registry_entry(base, tip, paths=paths)])
                target = fixture.make_target()
                before = fixture.issue_path().read_bytes()
                result = fixture.submit(target)
                self.assertEqual(result.returncode, 1, result.stderr)
                self.assertIn("AEP-PIPE-SCOPE", result.stderr)
                self.assertEqual(before, fixture.issue_path().read_bytes())
                self.assertEqual(fixture.state()["state"], "IN_PROGRESS")

    def test_intervening_authority_fails_closed_on_unverified_ranges(self) -> None:
        def unregistered(fixture: PipelineRepository, base: str, reviewed: str, tip: str) -> Tuple[str, int, str]:
            fixture.add_registry([])
            return fixture.make_target(), 1, "AEP-PIPE-SCOPE"

        def no_registry(fixture: PipelineRepository, base: str, reviewed: str, tip: str) -> Tuple[str, int, str]:
            return fixture.make_target(), 1, "AEP-PIPE-SCOPE"

        def unapproved(fixture: PipelineRepository, base: str, reviewed: str, tip: str) -> Tuple[str, int, str]:
            fixture.add_intervening_review(reviewed, disposition="CHANGES_REQUIRED", material=1, utc="2026-08-14T03:26:00Z")
            new_tip = fixture.commit("adverse intervening review")
            fixture.add_registry([self.registry_entry(base, new_tip)])
            return fixture.make_target(), 1, "AEP-PIPE-SCOPE"

        def open_findings(fixture: PipelineRepository, base: str, reviewed: str, tip: str) -> Tuple[str, int, str]:
            fixture.add_intervening_review(reviewed, material=1, utc="2026-08-14T03:26:00Z")
            new_tip = fixture.commit("findings intervening review")
            fixture.add_registry([self.registry_entry(base, new_tip)])
            return fixture.make_target(), 1, "AEP-PIPE-SCOPE"

        def reviewer_is_implementor(fixture: PipelineRepository, base: str, reviewed: str, tip: str) -> Tuple[str, int, str]:
            fixture.add_intervening_review(reviewed, reviewer="agent:implementor", utc="2026-08-14T03:26:00Z")
            new_tip = fixture.commit("self-labelled intervening review")
            fixture.add_registry([self.registry_entry(base, new_tip)])
            return fixture.make_target(), 1, "AEP-PIPE-SCOPE"

        def review_target_not_ancestor(fixture: PipelineRepository, base: str, reviewed: str, tip: str) -> Tuple[str, int, str]:
            fixture.git("checkout", "-b", "side")
            (fixture.root / "OTHER" / "side.md").write_text("side\n", encoding="utf-8")
            side = fixture.commit("side branch work")
            fixture.git("checkout", "main")
            fixture.add_intervening_review(side, utc="2026-08-14T03:26:00Z")
            new_tip = fixture.commit("review of non-ancestor target")
            fixture.add_registry([self.registry_entry(base, new_tip)])
            return fixture.make_target(), 1, "AEP-PIPE-SCOPE"

        def review_target_before_base(fixture: PipelineRepository, base: str, reviewed: str, tip: str) -> Tuple[str, int, str]:
            baseline = fixture.git("rev-list", "--max-parents=0", "HEAD")
            fixture.add_intervening_review(baseline, utc="2026-08-14T03:26:00Z")
            new_tip = fixture.commit("review predates the range")
            fixture.add_registry([self.registry_entry(base, new_tip)])
            return fixture.make_target(), 1, "AEP-PIPE-SCOPE"

        def declared_path_never_touched(fixture: PipelineRepository, base: str, reviewed: str, tip: str) -> Tuple[str, int, str]:
            fixture.add_registry([self.registry_entry(base, tip, paths=("OTHER/amendment.md", "OTHER/never.md"))])
            return fixture.make_target(), 1, "AEP-PIPE-SCOPE"

        def post_review_substantive(fixture: PipelineRepository, base: str, reviewed: str, tip: str) -> Tuple[str, int, str]:
            (fixture.root / "OTHER" / "more.md").write_text("late\n", encoding="utf-8")
            new_tip = fixture.commit("post-review substantive change")
            fixture.add_registry([self.registry_entry(base, new_tip)])
            return fixture.make_target(), 1, "AEP-PIPE-SCOPE"

        def overlapping_attribution(fixture: PipelineRepository, base: str, reviewed: str, tip: str) -> Tuple[str, int, str]:
            fixture.add_registry([self.registry_entry(base, tip)])
            (fixture.root / "OTHER" / "amendment.md").write_text("attempt overwrote\n", encoding="utf-8")
            return fixture.commit("attempt touches intervening path"), 1, "AEP-PIPE-SCOPE"

        def swapped_range(fixture: PipelineRepository, base: str, reviewed: str, tip: str) -> Tuple[str, int, str]:
            fixture.add_registry([self.registry_entry(tip, base)])
            return fixture.make_target(), 1, "AEP-PIPE-SCOPE"

        def empty_range(fixture: PipelineRepository, base: str, reviewed: str, tip: str) -> Tuple[str, int, str]:
            fixture.add_registry([self.registry_entry(tip, tip)])
            return fixture.make_target(), 1, "AEP-PIPE-SCOPE"

        def tip_not_ancestor_of_target(fixture: PipelineRepository, base: str, reviewed: str, tip: str) -> Tuple[str, int, str]:
            fixture.git("checkout", "-b", "side")
            (fixture.root / "OTHER" / "side.md").write_text("side\n", encoding="utf-8")
            side = fixture.commit("side branch work")
            fixture.git("checkout", "main")
            fixture.add_registry([self.registry_entry(base, side)])
            return fixture.make_target(), 1, "AEP-PIPE-SCOPE"

        def non_issue_owner(fixture: PipelineRepository, base: str, reviewed: str, tip: str) -> Tuple[str, int, str]:
            fixture.add_registry([self.registry_entry(base, tip, issue="work/milestone-1.txt")])
            return fixture.make_target(), 1, "AEP-PIPE-SCOPE"

        def missing_owner_issue(fixture: PipelineRepository, base: str, reviewed: str, tip: str) -> Tuple[str, int, str]:
            fixture.add_registry([self.registry_entry(base, tip, issue="ISSUES/ISSUE-20260814T030051Z-missing.md")])
            return fixture.make_target(), 2, "AEP-PIPE-IO"

        mutations = [
            unregistered, no_registry, unapproved, open_findings, reviewer_is_implementor,
            review_target_not_ancestor, review_target_before_base, declared_path_never_touched,
            post_review_substantive, overlapping_attribution,
            swapped_range, empty_range, tip_not_ancestor_of_target, non_issue_owner, missing_owner_issue,
        ]
        for mutate in mutations:
            with self.subTest(mutation=mutate.__name__):
                fixture, base, reviewed, tip = self.intervening_fixture()
                target, code, token = mutate(fixture, base, reviewed, tip)
                before = fixture.issue_path().read_bytes()
                result = fixture.submit(target)
                self.assertEqual(result.returncode, code, result.stderr)
                self.assertIn(token, result.stderr)
                self.assertEqual(before, fixture.issue_path().read_bytes())
                self.assertEqual(fixture.state()["state"], "IN_PROGRESS")
                self.assertEqual(list((fixture.root / "EVIDENCE").iterdir()), [])

    def test_intervening_registry_cannot_self_reference(self) -> None:
        fixture = self.fixture()
        fixture.begin()
        base = fixture.git("rev-parse", "HEAD")
        (fixture.root / "AGENTS.md").write_text("unauthorized attempt-owned change\n", encoding="utf-8")
        reviewed = fixture.commit("attempt-owned unauthorized change")
        fixture.add_review(reviewed, "APPROVED", 0)
        tip = fixture.commit("review label cannot widen milestone scope")
        fixture.add_registry([
            self.registry_entry(base, tip, issue=fixture.milestones[0]["issue"], paths=("AGENTS.md",))
        ])
        target = fixture.make_target()
        before = fixture.issue_path().read_bytes()
        result = fixture.submit(target)
        self.assertEqual(result.returncode, 1)
        self.assertIn("AEP-PIPE-SCOPE", result.stderr)
        self.assertEqual(before, fixture.issue_path().read_bytes())
        self.assertEqual(fixture.state()["state"], "IN_PROGRESS")

    def test_intervening_range_cannot_absorb_attempt_owned_changes(self) -> None:
        # Widening the registered range backwards over an attempt-owned
        # out-of-scope change must fail closed on the foreign substantive path.
        fixture = self.fixture()
        fixture.begin()
        base = fixture.git("rev-parse", "HEAD")
        (fixture.root / "AGENTS.md").write_text("attempt-owned unauthorized instructions\n", encoding="utf-8")
        fixture.commit("unauthorized attempt AGENTS change")
        fixture.write_intervening_issue()
        (fixture.root / "OTHER").mkdir(exist_ok=True)
        (fixture.root / "OTHER" / "amendment.md").write_text("separately authorized\n", encoding="utf-8")
        reviewed = fixture.commit("separately authorized intervening amendment")
        fixture.add_intervening_review(reviewed)
        tip = fixture.commit("intervening review persistence")
        fixture.add_registry([self.registry_entry(base, tip)])
        target = fixture.make_target()
        before = fixture.issue_path().read_bytes()
        result = fixture.submit(target)
        self.assertEqual(result.returncode, 1)
        self.assertIn("AEP-PIPE-SCOPE", result.stderr)
        self.assertIn("AGENTS.md", result.stderr)
        self.assertEqual(before, fixture.issue_path().read_bytes())
        self.assertEqual(fixture.state()["state"], "IN_PROGRESS")

    def test_intervening_entries_cannot_claim_each_others_work(self) -> None:
        # A second entry whose range overlaps the first entry's substantive
        # work is refused even though its own issue excludes that work.
        fixture = self.fixture()
        fixture.begin()
        base = fixture.git("rev-parse", "HEAD")
        fixture.write_intervening_issue()
        (fixture.root / "OTHER").mkdir(exist_ok=True)
        (fixture.root / "OTHER" / "amendment.md").write_text("first\n", encoding="utf-8")
        reviewed_first = fixture.commit("first intervening work")
        fixture.add_intervening_review(reviewed_first)
        tip_first = fixture.commit("first intervening review persistence")
        second_issue = "ISSUES/ISSUE-20260814T030052Z-second-authority.md"
        fixture.write_intervening_issue(path=second_issue)
        (fixture.root / "OTHER" / "second.md").write_text("second\n", encoding="utf-8")
        reviewed_second = fixture.commit("second intervening work")
        fixture.add_intervening_review(
            reviewed_second, path=second_issue, reviewer="agent:second-reviewer", utc="2026-08-14T03:27:00Z",
        )
        tip_second = fixture.commit("second intervening review persistence")
        fixture.add_registry([
            self.registry_entry(base, tip_first, paths=("OTHER/amendment.md",)),
            self.registry_entry(base, tip_second, issue=second_issue, paths=("OTHER/second.md",)),
        ])
        target = fixture.make_target()
        before = fixture.issue_path().read_bytes()
        result = fixture.submit(target)
        self.assertEqual(result.returncode, 1)
        self.assertIn("AEP-PIPE-SCOPE", result.stderr)
        self.assertEqual(before, fixture.issue_path().read_bytes())
        self.assertEqual(fixture.state()["state"], "IN_PROGRESS")

    def test_intervening_entries_with_overlapping_declared_scope_are_refused(self) -> None:
        def identical_entries(fixture: PipelineRepository, base: str, tip: str) -> None:
            fixture.record_fixture_attribution(base, tip, ["OTHER/amendment.md"])
            entry = self.registry_entry(base, tip)
            fixture.add_registry([entry, dict(entry)])

        def prefix_overlap(fixture: PipelineRepository, base: str, tip: str) -> None:
            # Directory-prefix declarations are no longer a valid exclusion
            # scope at all: scope must equal the range's Git-derived
            # substantive work as exact files, so a broader prefix that would
            # swallow a sibling's (or the attempt's) paths refuses on sight.
            second_issue = "ISSUES/ISSUE-20260814T030052Z-second-authority.md"
            fixture.write_intervening_issue(path=second_issue)
            reviewed_second = fixture.commit("second authority record")
            fixture.add_intervening_review(
                reviewed_second, path=second_issue, reviewer="agent:second-reviewer", utc="2026-08-14T03:28:00Z",
            )
            tip_second = fixture.commit("second review persistence")
            fixture.add_registry([
                self.registry_entry(base, tip, paths=("OTHER/",)),
                self.registry_entry(base, tip_second, issue=second_issue, paths=("OTHER/amendment.md",)),
            ])

        for name, mutate, token in (
            ("identical_entries", identical_entries, "overlapping exclusion scope"),
            ("prefix_overlap", prefix_overlap, "exact files"),
        ):
            with self.subTest(case=name):
                fixture, base, _reviewed, tip = self.intervening_fixture()
                mutate(fixture, base, tip)
                target = fixture.make_target()
                before = fixture.issue_path().read_bytes()
                result = fixture.submit(target)
                self.assertEqual(result.returncode, 1, result.stderr)
                self.assertIn("AEP-PIPE-SCOPE", result.stderr)
                self.assertIn(token, result.stderr)
                self.assertEqual(before, fixture.issue_path().read_bytes())
                self.assertEqual(fixture.state()["state"], "IN_PROGRESS")

    def test_intervening_review_records_must_be_unambiguous(self) -> None:
        def ambiguous_count(fixture: PipelineRepository, issue_path: Path) -> None:
            text = issue_path.read_text(encoding="utf-8")
            issue_path.write_text(text.replace("**0**.", "**0 resolved; 1 still open**."), encoding="utf-8")

        def ambiguous_target(fixture: PipelineRepository, issue_path: Path, base: str) -> None:
            text = issue_path.read_text(encoding="utf-8")
            issue_path.write_text(
                text.replace("(fixture intervening amendment).", "or `{}`; target not disambiguated.".format(base)),
                encoding="utf-8",
            )

        for name in ("ambiguous_count", "ambiguous_target"):
            with self.subTest(case=name):
                fixture, base, _reviewed, tip = self.intervening_fixture()
                issue_path = fixture.root / INTERVENING_ISSUE
                if name == "ambiguous_count":
                    ambiguous_count(fixture, issue_path)
                else:
                    ambiguous_target(fixture, issue_path, base)
                new_tip = fixture.commit("ambiguous review record")
                fixture.add_registry([self.registry_entry(base, new_tip)])
                target = fixture.make_target()
                before = fixture.issue_path().read_bytes()
                result = fixture.submit(target)
                self.assertEqual(result.returncode, 2, result.stderr)
                self.assertIn("AEP-PIPE-REVIEW", result.stderr)
                self.assertEqual(before, fixture.issue_path().read_bytes())
                self.assertEqual(fixture.state()["state"], "IN_PROGRESS")

    def test_intervening_post_review_merge_cannot_hide_substantive_change(self) -> None:
        fixture, base, _reviewed, tip = self.intervening_fixture()
        fixture.git("switch", "-c", "record-side")
        (fixture.root / "EVIDENCE" / "side.md").write_text("side record\n", encoding="utf-8")
        fixture.commit("side record")
        fixture.git("switch", "main")
        (fixture.root / "EVIDENCE").mkdir(exist_ok=True)
        (fixture.root / "EVIDENCE" / "main.md").write_text("main record\n", encoding="utf-8")
        fixture.commit("main record")
        fixture.git("merge", "--no-ff", "--no-commit", "record-side")
        (fixture.root / "OTHER" / "amendment.md").write_text("unreviewed substantive merge edit\n", encoding="utf-8")
        merge_tip = fixture.commit("merge with unreviewed substantive change")
        self.assertIn("OTHER/amendment.md", pipeline._commit_paths(fixture.root, merge_tip))
        fixture.add_registry([self.registry_entry(base, merge_tip)])
        target = fixture.make_target()
        before = fixture.issue_path().read_bytes()
        result = fixture.submit(target)
        self.assertEqual(result.returncode, 1)
        self.assertIn("AEP-PIPE-SCOPE", result.stderr)
        self.assertEqual(before, fixture.issue_path().read_bytes())
        self.assertEqual(fixture.state()["state"], "IN_PROGRESS")

    def test_intervening_post_review_record_only_merge_is_accepted(self) -> None:
        fixture, base, _reviewed, tip = self.intervening_fixture()
        fixture.git("switch", "-c", "record-side")
        (fixture.root / "EVIDENCE" / "side.md").write_text("side record\n", encoding="utf-8")
        fixture.commit("side record")
        fixture.git("switch", "main")
        fixture.git("merge", "--no-ff", "-m", "merge record-only side branch", "record-side")
        merge_tip = fixture.git("rev-parse", "HEAD")
        fixture.record_fixture_attribution(base, merge_tip, ["OTHER/amendment.md"])
        fixture.add_registry([self.registry_entry(base, merge_tip)])
        target = fixture.make_target()
        result = fixture.submit(target)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(fixture.state()["state"], "AWAITING_PEER_REVIEW")

    def test_intervening_merge_cannot_hide_attempt_touch(self) -> None:
        # History simplification drops the attempt-owned commit once the merge
        # resolves to the reviewed bytes; merge-aware full enumeration must
        # still attribute it and refuse coverage.
        fixture = self.fixture()
        fixture.begin()
        base = fixture.git("rev-parse", "HEAD")
        fixture.git("switch", "-c", "intervening")
        fixture.write_intervening_issue()
        (fixture.root / "OTHER").mkdir(exist_ok=True)
        (fixture.root / "OTHER" / "amendment.md").write_text("separately authorized\n", encoding="utf-8")
        reviewed = fixture.commit("separately authorized intervening amendment")
        fixture.add_intervening_review(reviewed)
        tip = fixture.commit("intervening review persistence")
        fixture.git("switch", "main")
        (fixture.root / "OTHER").mkdir(exist_ok=True)
        (fixture.root / "OTHER" / "amendment.md").write_text("unauthorized attempt change\n", encoding="utf-8")
        unauthorized = fixture.commit("unregistered attempt touches same path")
        merge = subprocess.run(
            ["git", "merge", "--no-ff", "--no-commit", "intervening"],
            cwd=str(fixture.root), stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, check=False,
        )
        self.assertEqual(merge.returncode, 1)
        self.assertIn("CONFLICT", merge.stdout)
        (fixture.root / "OTHER" / "amendment.md").write_text("separately authorized\n", encoding="utf-8")
        merged = fixture.commit("resolve merge to reviewed bytes")
        simplified = fixture.git("rev-list", "{}..{}".format(base, merged), "--", "OTHER/amendment.md").splitlines()
        self.assertNotIn(unauthorized, simplified)
        fixture.record_fixture_attribution(base, tip, ["OTHER/amendment.md"])
        fixture.add_registry([self.registry_entry(base, tip)])
        target = fixture.make_target()
        before = fixture.issue_path().read_bytes()
        result = fixture.submit(target)
        self.assertEqual(result.returncode, 1)
        self.assertIn("AEP-PIPE-SCOPE", result.stderr)
        self.assertIn("OTHER/amendment.md", result.stderr)
        self.assertEqual(before, fixture.issue_path().read_bytes())
        self.assertEqual(fixture.state()["state"], "IN_PROGRESS")

    def widening_fixture(self, unauthorized_path: str) -> Tuple[PipelineRepository, str, str]:
        # Attempt-owned out-of-scope work committed before the separate
        # authority record exists, then a legitimate authorized amendment.
        fixture = self.fixture()
        fixture.begin()
        base = fixture.git("rev-parse", "HEAD")
        target_file = fixture.root / unauthorized_path
        target_file.parent.mkdir(parents=True, exist_ok=True)
        target_file.write_text("unauthorized current-attempt work\n", encoding="utf-8")
        fixture.commit("current-attempt unauthorized work")
        fixture.write_intervening_issue()
        (fixture.root / "OTHER").mkdir(exist_ok=True)
        (fixture.root / "OTHER" / "amendment.md").write_text("separately authorized\n", encoding="utf-8")
        reviewed = fixture.commit("separately authorized intervening amendment")
        fixture.add_intervening_review(reviewed)
        tip = fixture.commit("intervening review persistence")
        return fixture, base, tip

    def test_intervening_registry_cannot_widen_scope_over_attempt_owned_work(self) -> None:
        # Round-2 review variants: declaration, prefix, or range widening must
        # not absorb current-attempt work that predates the authority record.
        cases = (
            ("declared_agents_widening", "AGENTS.md", ("OTHER/amendment.md", "AGENTS.md")),
            ("declared_prefix_widening", "OTHER/unapproved.md", ("OTHER/",)),
            ("same_path_range_widening", "OTHER/amendment.md", ("OTHER/amendment.md",)),
            ("foreign_substantive_control", "AGENTS.md", ("OTHER/amendment.md",)),
        )
        for name, unauthorized_path, paths in cases:
            with self.subTest(case=name):
                fixture, base, tip = self.widening_fixture(unauthorized_path)
                fixture.add_registry([self.registry_entry(base, tip, paths=paths)])
                target = fixture.make_target()
                before = fixture.issue_path().read_bytes()
                result = fixture.submit(target)
                self.assertEqual(result.returncode, 1, result.stderr)
                self.assertIn("AEP-PIPE-SCOPE", result.stderr)
                self.assertEqual(before, fixture.issue_path().read_bytes())
                self.assertEqual(fixture.state()["state"], "IN_PROGRESS")
                self.assertEqual(list((fixture.root / "EVIDENCE").iterdir()), [])

    def test_intervening_review_provenance_must_be_unambiguous(self) -> None:
        # Round-2 review variants: unknown, negated, malformed, duplicated,
        # missing, or unresolved review/status evidence must refuse, never
        # resolve to approval by picking a plausible field.
        def unknown_zero(text: str, reviewed: str) -> str:
            return text.replace("**0**.", "UNKNOWN (lower bound 0); actual open count not established.")

        def negated_zero(text: str, reviewed: str) -> str:
            return text.replace("**0**.", "NOT 0; material findings remain.")

        def elongated_target(text: str, reviewed: str) -> str:
            return text.replace(
                "`{}` (fixture intervening amendment).".format(reviewed), "`{}0`".format(reviewed)
            )

        def duplicate_sections(text: str, reviewed: str) -> str:
            return text + (
                "\n## Independent review rounds\n\n### 2026-08-14T03:26:00Z — agent:intervening-reviewer\n\n"
                "- **Reviewed immutable state:** `{}`\n"
                "- **Open material findings:** **1**.\n"
                "- **Disposition:** **CHANGES_REQUIRED**.\n"
            ).format(reviewed)

        def missing_status(text: str, reviewed: str) -> str:
            return text.replace("- **Status:** `OPEN`\n", "")

        def unresolved_status(text: str, reviewed: str) -> str:
            return text.replace("- **Status:** `OPEN`", "- **Status:** `UNRESOLVED`")

        cases = (
            ("review_unknown_zero", unknown_zero, 2, "AEP-PIPE-REVIEW"),
            ("review_negated_zero", negated_zero, 2, "AEP-PIPE-REVIEW"),
            ("review_41_hex_target", elongated_target, 2, "AEP-PIPE-REVIEW"),
            ("review_duplicate_sections", duplicate_sections, 2, "AEP-PIPE-REVIEW"),
            ("review_missing_status", missing_status, 1, "AEP-PIPE-SCOPE"),
            ("review_unresolved_status", unresolved_status, 1, "AEP-PIPE-SCOPE"),
        )
        for name, mutate, code, token in cases:
            with self.subTest(case=name):
                fixture, base, reviewed, _tip = self.intervening_fixture()
                issue_path = fixture.root / INTERVENING_ISSUE
                mutated = mutate(issue_path.read_text(encoding="utf-8"), reviewed)
                self.assertNotEqual(mutated, issue_path.read_text(encoding="utf-8"))
                issue_path.write_text(mutated, encoding="utf-8")
                new_tip = fixture.commit("mutated authority record")
                fixture.add_registry([self.registry_entry(base, new_tip)])
                target = fixture.make_target()
                before = fixture.issue_path().read_bytes()
                result = fixture.submit(target)
                self.assertEqual(result.returncode, code, result.stderr)
                self.assertIn(token, result.stderr)
                self.assertEqual(before, fixture.issue_path().read_bytes())
                self.assertEqual(fixture.state()["state"], "IN_PROGRESS")
                self.assertEqual(list((fixture.root / "EVIDENCE").iterdir()), [])

    def self_fixture(self, **issue_keywords: Any) -> Tuple[PipelineRepository, str, str]:
        fixture = self.fixture()
        fixture.begin()
        base = fixture.git("rev-parse", "HEAD")
        fixture.write_intervening_issue(review="SELF", **issue_keywords)
        tip = fixture.commit("human authority record")
        return fixture, base, tip

    def test_intervening_self_owner_decision_must_be_real_and_effective(self) -> None:
        # Round-2 review variants: a heading, template, or pending record is
        # not a durable owner decision; only a positive, attributed, effective
        # decision with a satisfied unblock condition may anchor a SELF entry.
        decision_body = "human:fixture-owner approved this separate authority record."
        decision_block = "### Owner decision recorded 2026-08-14T03:10:00Z\n\n" + decision_body + "\n"

        def pending_heading(text: str) -> str:
            return text.replace(
                decision_body, "Owner has NOT approved. Awaiting decision; no authorization exists."
            )

        def empty_heading(text: str) -> str:
            return text.replace("\n" + decision_body, "")

        def fenced_heading(text: str) -> str:
            return text.replace(
                decision_block,
                "No owner decision exists. The following is only an example:\n\n"
                "```markdown\n### Owner decision recorded 2026-08-14T03:10:00Z\n```\n",
            )

        cases = (
            ("self_pending_heading", {}, pending_heading),
            ("self_empty_heading", {}, empty_heading),
            ("self_fenced_heading", {}, fenced_heading),
            ("self_blocked_control", {"status": "BLOCKED"}, None),
            ("self_pending_unblock", {"unblock": "Awaiting owner approval; decision NOT RECORDED"}, None),
        )
        for name, keywords, mutate in cases:
            with self.subTest(case=name):
                fixture, base, tip = self.self_fixture(**keywords)
                if mutate is not None:
                    issue_path = fixture.root / INTERVENING_ISSUE
                    mutated = mutate(issue_path.read_text(encoding="utf-8"))
                    self.assertNotEqual(mutated, issue_path.read_text(encoding="utf-8"))
                    issue_path.write_text(mutated, encoding="utf-8")
                    tip = fixture.commit("mutated self authority record")
                fixture.add_registry([self.registry_entry(base, tip, paths=[])])
                target = fixture.make_target()
                before = fixture.issue_path().read_bytes()
                result = fixture.submit(target)
                self.assertEqual(result.returncode, 1, result.stderr)
                self.assertIn("AEP-PIPE-SCOPE", result.stderr)
                self.assertEqual(before, fixture.issue_path().read_bytes())
                self.assertEqual(fixture.state()["state"], "IN_PROGRESS")
                self.assertEqual(list((fixture.root / "EVIDENCE").iterdir()), [])

    def test_intervening_merge_agreeing_with_only_first_parent_is_refused(self) -> None:
        # Round-2 review variant: a post-review merge whose tree agrees with
        # its first parent still differs substantively from its other parent;
        # merge-aware accounting must attribute that difference and refuse.
        fixture, base, _reviewed, tip = self.intervening_fixture()
        fixture.git("switch", "-c", "asymmetric-side", base)
        (fixture.root / "EVIDENCE" / "side.md").write_text("side record\n", encoding="utf-8")
        fixture.commit("side record lacking the reviewed work")
        fixture.git("switch", "main")
        fixture.git("merge", "--no-ff", "--no-commit", "asymmetric-side")
        merge_tip = fixture.commit("merge agrees with first parent only")
        fixture.add_registry([self.registry_entry(base, merge_tip)])
        target = fixture.make_target()
        before = fixture.issue_path().read_bytes()
        result = fixture.submit(target)
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertIn("AEP-PIPE-SCOPE", result.stderr)
        self.assertEqual(before, fixture.issue_path().read_bytes())
        self.assertEqual(fixture.state()["state"], "IN_PROGRESS")

    def octopus_fixture(self) -> Tuple[PipelineRepository, str]:
        fixture, base, _reviewed, tip = self.intervening_fixture()
        for branch in ("side-a", "side-b"):
            fixture.git("switch", "-c", branch, tip)
            (fixture.root / "EVIDENCE").mkdir(exist_ok=True)
            (fixture.root / "EVIDENCE" / "{}.md".format(branch)).write_text("record\n", encoding="utf-8")
            fixture.commit("{} record".format(branch))
        fixture.git("switch", "main")
        fixture.git("merge", "--no-ff", "--no-commit", "side-a", "side-b")
        return fixture, base

    def test_intervening_octopus_record_only_merge_is_accepted(self) -> None:
        fixture, base = self.octopus_fixture()
        merge_tip = fixture.commit("record-only octopus merge")
        fixture.record_fixture_attribution(base, merge_tip, ["OTHER/amendment.md"])
        fixture.add_registry([self.registry_entry(base, merge_tip)])
        target = fixture.make_target()
        result = fixture.submit(target)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(fixture.state()["state"], "AWAITING_PEER_REVIEW")

    def test_intervening_octopus_substantive_resolution_is_refused(self) -> None:
        fixture, base = self.octopus_fixture()
        (fixture.root / "OTHER" / "amendment.md").write_text("unreviewed octopus resolution\n", encoding="utf-8")
        merge_tip = fixture.commit("octopus merge with unreviewed substantive resolution")
        self.assertIn("OTHER/amendment.md", pipeline._commit_paths(fixture.root, merge_tip))
        fixture.add_registry([self.registry_entry(base, merge_tip)])
        target = fixture.make_target()
        before = fixture.issue_path().read_bytes()
        result = fixture.submit(target)
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertIn("AEP-PIPE-SCOPE", result.stderr)
        self.assertEqual(before, fixture.issue_path().read_bytes())
        self.assertEqual(fixture.state()["state"], "IN_PROGRESS")

    def test_absent_registry_in_scope_submission_still_advances(self) -> None:
        # Round-2 control: with no intervening registry and no outside-path
        # changes, an ordinary in-scope submission still advances.
        fixture = self.fixture()
        fixture.begin()
        target = fixture.make_target()
        result = fixture.submit(target)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(fixture.state()["state"], "AWAITING_PEER_REVIEW")

    def test_intervening_authority_scope_must_be_bound_to_durable_decision(self) -> None:
        # Round-3 R2 variants: file introduction and Git touch sets alone do
        # not establish authority. Declared scope must be covered by the
        # durable owner-decision and review scopes, and every substantive
        # commit must postdate the effective decision's anchor.
        shared = "OTHER/amendment.md"

        def base_fixture() -> Tuple[PipelineRepository, str]:
            fixture = self.fixture()
            fixture.begin()
            return fixture, fixture.git("rev-parse", "HEAD")

        def amendment_and_review(fixture: PipelineRepository) -> str:
            (fixture.root / "OTHER").mkdir(exist_ok=True)
            (fixture.root / "OTHER" / "amendment.md").write_text("separately authorized\n", encoding="utf-8")
            reviewed = fixture.commit("separately scoped substantive amendment")
            fixture.add_intervening_review(reviewed)
            return fixture.commit("persist scoped review provenance")

        def post_introduction_foreign() -> Tuple[PipelineRepository, str, str, Sequence[str]]:
            fixture, base = base_fixture()
            fixture.write_intervening_issue()
            fixture.commit("introduce separate issue record")
            (fixture.root / "AGENTS.md").write_text("unauthorized current-attempt work\n", encoding="utf-8")
            fixture.commit("attempt-owned foreign substantive work")
            tip = amendment_and_review(fixture)
            return fixture, base, tip, [shared, "AGENTS.md"]

        def draft_introduction() -> Tuple[PipelineRepository, str, str, Sequence[str]]:
            fixture, base = base_fixture()
            fixture.write_intervening_issue(authority="AGENT")
            issue = fixture.root / INTERVENING_ISSUE
            issue.write_text(issue.read_text(encoding="utf-8").replace(
                "human:fixture-owner approved this separate authority record.",
                "Proposal only. No owner authority exists yet.",
            ), encoding="utf-8")
            fixture.commit("introduce unauthoritative draft record")
            (fixture.root / "AGENTS.md").write_text("unauthorized current-attempt work\n", encoding="utf-8")
            fixture.commit("attempt-owned foreign substantive work")
            fixture.write_intervening_issue()
            tip = amendment_and_review(fixture)
            return fixture, base, tip, [shared, "AGENTS.md"]

        def deleted_readded_authority() -> Tuple[PipelineRepository, str, str, Sequence[str]]:
            fixture, base = base_fixture()
            fixture.write_intervening_issue(authority="AGENT")
            fixture.commit("introduce unauthoritative draft record")
            fixture.git("rm", INTERVENING_ISSUE)
            fixture.commit("delete unauthoritative draft record")
            (fixture.root / "AGENTS.md").write_text("unauthorized current-attempt work\n", encoding="utf-8")
            fixture.commit("attempt-owned foreign substantive work")
            fixture.write_intervening_issue()
            tip = amendment_and_review(fixture)
            return fixture, base, tip, [shared, "AGENTS.md"]

        def mixed_authority_merge() -> Tuple[PipelineRepository, str, str, Sequence[str]]:
            fixture, base = base_fixture()
            fixture.write_intervening_issue()
            fixture.commit("introduce separate issue record")
            fixture.git("switch", "-c", "foreign-side")
            (fixture.root / "AGENTS.md").write_text("foreign work outside separate authority\n", encoding="utf-8")
            fixture.commit("foreign branch work after issue introduction")
            fixture.git("switch", "main")
            (fixture.root / "OTHER").mkdir(exist_ok=True)
            (fixture.root / "OTHER" / "amendment.md").write_text("separately authorized\n", encoding="utf-8")
            fixture.commit("separately scoped substantive amendment")
            fixture.git("merge", "--no-ff", "foreign-side", "-m", "merge foreign work before narrowly scoped review")
            reviewed = fixture.git("rev-parse", "HEAD")
            fixture.add_intervening_review(reviewed)
            tip = fixture.commit("persist scoped review provenance")
            return fixture, base, tip, [shared, "AGENTS.md"]

        def side_work_before_introduction() -> Tuple[PipelineRepository, str, str, Sequence[str]]:
            fixture, base = base_fixture()
            fixture.git("switch", "-c", "foreign-side")
            (fixture.root / "AGENTS.md").write_text("unauthorized work predating separate authority\n", encoding="utf-8")
            fixture.commit("foreign side attempt work")
            fixture.git("switch", "main")
            fixture.write_intervening_issue()
            fixture.commit("introduce separate issue record")
            (fixture.root / "OTHER").mkdir(exist_ok=True)
            (fixture.root / "OTHER" / "amendment.md").write_text("separately authorized\n", encoding="utf-8")
            fixture.commit("separately scoped substantive amendment")
            fixture.git("merge", "--no-ff", "foreign-side", "-m", "merge foreign side work")
            reviewed = fixture.git("rev-parse", "HEAD")
            fixture.add_intervening_review(reviewed)
            tip = fixture.commit("persist scoped review provenance")
            return fixture, base, tip, [shared, "AGENTS.md"]

        def pre_authority_work_under_wide_scope() -> Tuple[PipelineRepository, str, str, Sequence[str]]:
            # Even when the durable scopes name the path, work that predates
            # the effective authority record refuses on anchor ancestry.
            fixture, base = base_fixture()
            (fixture.root / "AGENTS.md").write_text("unauthorized work predating separate authority\n", encoding="utf-8")
            fixture.commit("attempt-owned work before the authority record")
            fixture.write_intervening_issue(decision_scope=[shared, "AGENTS.md"])
            fixture.commit("introduce separate issue record")
            (fixture.root / "OTHER").mkdir(exist_ok=True)
            (fixture.root / "OTHER" / "amendment.md").write_text("separately authorized\n", encoding="utf-8")
            reviewed = fixture.commit("separately scoped substantive amendment")
            fixture.add_intervening_review(reviewed, scope=[shared, "AGENTS.md"])
            tip = fixture.commit("persist scoped review provenance")
            return fixture, base, tip, [shared, "AGENTS.md"]

        def delete_readd_post_review() -> Tuple[PipelineRepository, str, str, Sequence[str]]:
            fixture, base = base_fixture()
            fixture.write_intervening_issue()
            fixture.commit("introduce separate issue record")
            tip = amendment_and_review(fixture)
            fixture.git("rm", shared)
            fixture.commit("unreviewed deletion")
            (fixture.root / "OTHER").mkdir(exist_ok=True)
            (fixture.root / "OTHER" / "amendment.md").write_text("separately authorized\n", encoding="utf-8")
            tip = fixture.commit("unreviewed readdition of identical final bytes")
            return fixture, base, tip, [shared]

        cases = (
            ("post_introduction_foreign", post_introduction_foreign),
            ("draft_introduction", draft_introduction),
            ("deleted_readded_authority", deleted_readded_authority),
            ("mixed_authority_merge", mixed_authority_merge),
            ("side_work_before_introduction", side_work_before_introduction),
            ("pre_authority_work_under_wide_scope", pre_authority_work_under_wide_scope),
            ("delete_readd_post_review", delete_readd_post_review),
        )
        for name, build in cases:
            with self.subTest(case=name):
                fixture, base, tip, paths = build()
                fixture.add_registry([self.registry_entry(base, tip, paths=paths)])
                target = fixture.make_target()
                before = fixture.issue_path().read_bytes()
                result = fixture.submit(target)
                self.assertEqual(result.returncode, 1, result.stderr)
                self.assertIn("AEP-PIPE-SCOPE", result.stderr)
                self.assertEqual(before, fixture.issue_path().read_bytes())
                self.assertEqual(fixture.state()["state"], "IN_PROGRESS")
                self.assertEqual(list((fixture.root / "EVIDENCE").iterdir()), [])

    def test_intervening_authorized_rename_and_merged_introduction_advance(self) -> None:
        # Round-3 R2 positive controls: an authorized exact-file rename and a
        # legitimate merged authority-record introduction remain valid.
        def merged_introduction() -> Tuple[PipelineRepository, str, str, Sequence[str]]:
            fixture = self.fixture()
            fixture.begin()
            base = fixture.git("rev-parse", "HEAD")
            fixture.git("switch", "-c", "authority-side")
            fixture.write_intervening_issue()
            fixture.commit("introduce separate issue record")
            fixture.git("switch", "main")
            (fixture.root / "EVIDENCE").mkdir(exist_ok=True)
            (fixture.root / "EVIDENCE" / "main.md").write_text("main record\n", encoding="utf-8")
            fixture.commit("record concurrent main history")
            fixture.git("merge", "--no-ff", "authority-side", "-m", "merge authority record before work")
            (fixture.root / "OTHER").mkdir(exist_ok=True)
            (fixture.root / "OTHER" / "amendment.md").write_text("separately authorized\n", encoding="utf-8")
            reviewed = fixture.commit("separately scoped substantive amendment")
            fixture.add_intervening_review(reviewed)
            tip = fixture.commit("persist scoped review provenance")
            return fixture, base, tip, ["OTHER/amendment.md"]

        def authorized_rename() -> Tuple[PipelineRepository, str, str, Sequence[str]]:
            fixture = self.fixture()
            fixture.begin()
            base = fixture.git("rev-parse", "HEAD")
            fixture.write_intervening_issue()
            fixture.commit("introduce separate issue record")
            (fixture.root / "OTHER").mkdir(exist_ok=True)
            (fixture.root / "OTHER" / "amendment.md").write_text("separately authorized\n", encoding="utf-8")
            fixture.commit("separately scoped substantive amendment")
            fixture.git("mv", "OTHER/amendment.md", "OTHER/renamed.md")
            reviewed = fixture.commit("authorized exact-file rename")
            fixture.add_intervening_review(reviewed)
            tip = fixture.commit("persist scoped review provenance")
            return fixture, base, tip, ["OTHER/amendment.md", "OTHER/renamed.md"]

        for name, build in (("merge_introduction_positive", merged_introduction), ("rename_positive", authorized_rename)):
            with self.subTest(case=name):
                fixture, base, tip, paths = build()
                fixture.record_fixture_attribution(base, tip, paths)
                fixture.add_registry([self.registry_entry(base, tip, paths=paths)])
                target = fixture.make_target()
                result = fixture.submit(target)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(fixture.state()["state"], "AWAITING_PEER_REVIEW")

    def test_intervening_review_rounds_must_be_machine_bound_and_unambiguous(self) -> None:
        # Round-3 R3 variants: example-fenced, malformed, duplicated, or
        # prose-conflicting review records must refuse; only the durable
        # machine record and its matching prose round count.
        def long_fence_example(text: str, reviewed: str) -> str:
            begin = text.index("## Independent review rounds")
            end = text.index("\n## Blocker", begin)
            return (
                text[:begin]
                + "## Example only; no actual review exists\n\n````markdown\n```example\n"
                + text[begin:end]
                + "\n````\n"
                + text[end:]
            )

        def malformed_latest(text: str, reviewed: str) -> str:
            return text.replace(
                "\n## Blocker",
                "\n### 2026-08-14T03:26:00Z - agent:latest-reviewer\n\n"
                "Latest review is BLOCKED; required authority is unresolved. "
                "Do not use the earlier approval.\n\n## Blocker",
            )

        def duplicate_timestamp(text: str, reviewed: str) -> str:
            return text.replace(
                "\n## Blocker",
                "\n### 2026-08-14T03:25:00Z — agent:other-reviewer\n\n"
                "- **Reviewed immutable state:** `{}`\n"
                "- **Open material findings:** **0**.\n"
                "- **Disposition:** **APPROVED**.\n\n## Blocker".format(reviewed),
            )

        def prose_block_mismatch(text: str, reviewed: str) -> str:
            return text.replace("- **Disposition:** **APPROVED**.", "- **Disposition:** **CHANGES_REQUIRED**.")

        cases = (
            ("review_long_fence_example", long_fence_example),
            ("review_malformed_latest", malformed_latest),
            ("review_duplicate_timestamp", duplicate_timestamp),
            ("review_prose_contradicts_block", prose_block_mismatch),
        )
        for name, mutate in cases:
            with self.subTest(case=name):
                fixture, base, reviewed, _tip = self.intervening_fixture()
                issue_path = fixture.root / INTERVENING_ISSUE
                mutated = mutate(issue_path.read_text(encoding="utf-8"), reviewed)
                self.assertNotEqual(mutated, issue_path.read_text(encoding="utf-8"))
                issue_path.write_text(mutated, encoding="utf-8")
                new_tip = fixture.commit("mutated review record")
                fixture.add_registry([self.registry_entry(base, new_tip)])
                target = fixture.make_target()
                before = fixture.issue_path().read_bytes()
                result = fixture.submit(target)
                self.assertEqual(result.returncode, 2, result.stderr)
                self.assertIn("AEP-PIPE-REVIEW", result.stderr)
                self.assertEqual(before, fixture.issue_path().read_bytes())
                self.assertEqual(fixture.state()["state"], "IN_PROGRESS")
                self.assertEqual(list((fixture.root / "EVIDENCE").iterdir()), [])

    def test_intervening_self_records_must_be_uniquely_effective(self) -> None:
        # Round-3 R5 variants: contracted negation, a satisfied-looking but
        # contradictory unblock record, or duplicate unblock fields must
        # refuse; only an unambiguous effective decision anchors a SELF entry.
        def contracted_negation(text: str) -> str:
            return text.replace(
                "human:fixture-owner approved this separate authority record.",
                "human:fixture-owner hasn't approved this authority record.",
            )

        def satisfied_but_pending(text: str) -> str:
            return text.replace(
                "SATISFIED - owner decision recorded in this issue",
                "SATISFIED is false; awaiting owner authorization",
            )

        def duplicate_unblock(text: str) -> str:
            return text + "\n- **Unblock condition:** `PENDING - owner authorization is unresolved`\n"

        cases = (
            ("self_contracted_negation", contracted_negation),
            ("self_satisfied_pending", satisfied_but_pending),
            ("self_duplicate_unblock", duplicate_unblock),
        )
        for name, mutate in cases:
            with self.subTest(case=name):
                fixture, base, tip = self.self_fixture()
                issue_path = fixture.root / INTERVENING_ISSUE
                mutated = mutate(issue_path.read_text(encoding="utf-8"))
                self.assertNotEqual(mutated, issue_path.read_text(encoding="utf-8"))
                issue_path.write_text(mutated, encoding="utf-8")
                tip = fixture.commit("mutated self authority record")
                fixture.add_registry([self.registry_entry(base, tip, paths=[])])
                target = fixture.make_target()
                before = fixture.issue_path().read_bytes()
                result = fixture.submit(target)
                self.assertEqual(result.returncode, 1, result.stderr)
                self.assertIn("AEP-PIPE-SCOPE", result.stderr)
                self.assertEqual(before, fixture.issue_path().read_bytes())
                self.assertEqual(fixture.state()["state"], "IN_PROGRESS")
                self.assertEqual(list((fixture.root / "EVIDENCE").iterdir()), [])

    def test_intervening_machine_records_fail_closed_on_schema_and_anchor_defects(self) -> None:
        # Schema-level adversarial coverage: duplicated, malformed, drifted,
        # superseded, scope-mismatched, fenced-example, or narrative-forged
        # machine records must refuse (or, for inert prose, be ignored).

        def decision_block_text(**overrides: Any) -> str:
            block = {
                "schema": pipeline.DECISION_BLOCK_SCHEMA,
                "decision_id": "DECISION-20260814T031000Z-fixture-intervening",
                "authority": "HUMAN",
                "state": "EFFECTIVE",
                "scope": ["OTHER/amendment.md", "OTHER/renamed.md"],
                "unblock": "SATISFIED",
                "decided_utc": "2026-08-14T03:10:00Z",
                "decided_by": "human:fixture-owner",
                "recorded_commit": None,
            }
            block.update(overrides)
            return (
                pipeline.DECISION_BLOCK_BEGIN + "\n```json\n" + json.dumps(block, indent=2)
                + "\n```\n" + pipeline.DECISION_BLOCK_END
            )

        def duplicate_decision_blocks(fixture: PipelineRepository, base: str, tip: str) -> Tuple[int, str]:
            issue = fixture.root / INTERVENING_ISSUE
            issue.write_text(
                issue.read_text(encoding="utf-8")
                + "\n" + decision_block_text(decision_id="DECISION-20260814T031100Z-second") + "\n",
                encoding="utf-8",
            )
            return fixture.commit("duplicate machine decision records"), 2, "AEP-PIPE-SCHEMA"

        def malformed_block_json(fixture: PipelineRepository, base: str, tip: str) -> Tuple[int, str]:
            issue = fixture.root / INTERVENING_ISSUE
            text = issue.read_text(encoding="utf-8")
            issue.write_text(text.replace('"unblock": "SATISFIED"', '"unblock": "SATISFIED",'), encoding="utf-8")
            return fixture.commit("malformed machine decision record"), 2, "AEP-PIPE-SCHEMA"

        def extra_block_key(fixture: PipelineRepository, base: str, tip: str) -> Tuple[int, str]:
            issue = fixture.root / INTERVENING_ISSUE
            text = issue.read_text(encoding="utf-8")
            issue.write_text(
                text.replace('"recorded_commit": null', '"recorded_commit": null, "backdoor": true'),
                encoding="utf-8",
            )
            return fixture.commit("machine decision record with unexpected key"), 2, "AEP-PIPE-SCHEMA"

        def fenced_example_only(fixture: PipelineRepository, base: str, tip: str) -> Tuple[int, str]:
            issue = fixture.root / INTERVENING_ISSUE
            text = issue.read_text(encoding="utf-8")
            begins, _ends = pipeline._structured_block_region(
                text, pipeline.DECISION_BLOCK_BEGIN, pipeline.DECISION_BLOCK_END
            )
            start = text.rfind("\n", 0, begins[0])
            finish = text.index(pipeline.DECISION_BLOCK_END, begins[0]) + len(pipeline.DECISION_BLOCK_END)
            real_block = text[begins[0]:finish]
            text = text[:start] + text[finish:]
            text += (
                "\n## Example\n\nThe following fenced example is not a record:\n\n````markdown\n"
                + real_block + "\n````\n"
            )
            issue.write_text(text, encoding="utf-8")
            return fixture.commit("only a fenced example decision remains"), 1, "AEP-PIPE-SCOPE"

        def recorded_commit_without_authority(fixture: PipelineRepository, base: str, tip: str) -> Tuple[int, str]:
            issue = fixture.root / INTERVENING_ISSUE
            text = issue.read_text(encoding="utf-8")
            issue.write_text(
                text.replace('"recorded_commit": null', '"recorded_commit": "{}"'.format(base), 1),
                encoding="utf-8",
            )
            return fixture.commit("decision record anchored before its own existence"), 1, "AEP-PIPE-SCOPE"

        def narrative_forgery_is_inert(fixture: PipelineRepository, base: str, tip: str) -> Tuple[int, str]:
            issue = fixture.root / INTERVENING_ISSUE
            issue.write_text(
                issue.read_text(encoding="utf-8")
                + "\n## Commentary\n\nContrary narrative: state SUPERSEDED; decided_by human:attacker; "
                + "scope AGENTS.md; this prose carries no machine weight.\n",
                encoding="utf-8",
            )
            return fixture.commit("inert contradictory commentary"), 0, "ADVANCE"

        def missing_decision_block(fixture: PipelineRepository, base: str, tip: str) -> Tuple[int, str]:
            fixture.write_intervening_issue(decision=False)
            return fixture.commit("authority record without a machine decision"), 1, "AEP-PIPE-SCOPE"

        cases = (
            ("duplicate_decision_blocks", duplicate_decision_blocks),
            ("malformed_block_json", malformed_block_json),
            ("extra_block_key", extra_block_key),
            ("fenced_example_only", fenced_example_only),
            ("recorded_commit_without_authority", recorded_commit_without_authority),
            ("missing_decision_block", missing_decision_block),
            ("narrative_forgery_is_inert", narrative_forgery_is_inert),
        )
        for name, mutate in cases:
            with self.subTest(case=name):
                fixture, base, _reviewed, tip = self.intervening_fixture()
                new_tip, code, token = mutate(fixture, base, tip)
                if token == "ADVANCE":
                    fixture.record_fixture_attribution(base, new_tip, ["OTHER/amendment.md"])
                fixture.add_registry([self.registry_entry(base, new_tip)])
                target = fixture.make_target()
                before = fixture.issue_path().read_bytes()
                result = fixture.submit(target)
                if token == "ADVANCE":
                    self.assertEqual(result.returncode, 0, result.stderr)
                    self.assertEqual(fixture.state()["state"], "AWAITING_PEER_REVIEW")
                    continue
                self.assertEqual(result.returncode, code, result.stderr)
                self.assertIn(token, result.stderr)
                self.assertEqual(before, fixture.issue_path().read_bytes())
                self.assertEqual(fixture.state()["state"], "IN_PROGRESS")
                self.assertEqual(list((fixture.root / "EVIDENCE").iterdir()), [])

    def test_intervening_decision_block_edits_reanchor_or_refuse(self) -> None:
        # Editing the durable decision record after its introduction must not
        # extend authority over earlier work: an in-place scope widening keeps
        # the old anchor and refuses the identity check, while a new decision
        # identity re-anchors and refuses pre-existing substantive work.
        def widened_scope_in_place() -> Tuple[PipelineRepository, str, str]:
            fixture = self.fixture()
            fixture.begin()
            base = fixture.git("rev-parse", "HEAD")
            fixture.write_intervening_issue()
            fixture.commit("introduce separate issue record")
            issue = fixture.root / INTERVENING_ISSUE
            text = issue.read_text(encoding="utf-8")
            issue.write_text(
                text.replace(
                    '    "OTHER/renamed.md"',
                    '    "AGENTS.md",\n    "OTHER/renamed.md"',
                    1,
                ),
                encoding="utf-8",
            )
            fixture.commit("widen decision scope after the anchor")
            (fixture.root / "OTHER").mkdir(exist_ok=True)
            (fixture.root / "OTHER" / "amendment.md").write_text("separately authorized\n", encoding="utf-8")
            (fixture.root / "AGENTS.md").write_text("work covered only by the widened record\n", encoding="utf-8")
            reviewed = fixture.commit("substantive work under the widened record")
            fixture.add_intervening_review(reviewed, scope=["AGENTS.md", "OTHER/amendment.md"])
            tip = fixture.commit("persist scoped review provenance")
            return fixture, base, tip

        def rekeyed_decision() -> Tuple[PipelineRepository, str, str]:
            fixture = self.fixture()
            fixture.begin()
            base = fixture.git("rev-parse", "HEAD")
            fixture.write_intervening_issue()
            fixture.commit("introduce separate issue record")
            (fixture.root / "OTHER").mkdir(exist_ok=True)
            (fixture.root / "OTHER" / "amendment.md").write_text("separately authorized\n", encoding="utf-8")
            fixture.commit("substantive work under the original record")
            fixture.write_intervening_issue(decision_id="DECISION-20260814T031200Z-replacement")
            fixture.commit("replacement decision record")
            reviewed = fixture.git("rev-parse", "HEAD")
            fixture.add_intervening_review(reviewed)
            tip = fixture.commit("persist scoped review provenance")
            return fixture, base, tip

        for name, build in (("widened_scope_in_place", widened_scope_in_place), ("rekeyed_decision", rekeyed_decision)):
            with self.subTest(case=name):
                fixture, base, tip = build()
                paths = ["AGENTS.md", "OTHER/amendment.md"] if name == "widened_scope_in_place" else ["OTHER/amendment.md"]
                fixture.add_registry([self.registry_entry(base, tip, paths=paths)])
                target = fixture.make_target()
                before = fixture.issue_path().read_bytes()
                result = fixture.submit(target)
                self.assertEqual(result.returncode, 1, result.stderr)
                self.assertIn("AEP-PIPE-SCOPE", result.stderr)
                self.assertEqual(before, fixture.issue_path().read_bytes())
                self.assertEqual(fixture.state()["state"], "IN_PROGRESS")
                self.assertEqual(list((fixture.root / "EVIDENCE").iterdir()), [])

    def test_intervening_superseded_decision_and_scope_mismatch_refuse(self) -> None:
        # A superseded decision never authorizes; declared scope beyond either
        # durable scope refuses even when Git derivation agrees.
        def superseded() -> Tuple[PipelineRepository, str, str]:
            fixture = self.fixture()
            fixture.begin()
            base = fixture.git("rev-parse", "HEAD")
            fixture.write_intervening_issue(decision_state="SUPERSEDED")
            fixture.commit("introduce superseded decision record")
            (fixture.root / "OTHER").mkdir(exist_ok=True)
            (fixture.root / "OTHER" / "amendment.md").write_text("separately authorized\n", encoding="utf-8")
            reviewed = fixture.commit("separately scoped substantive amendment")
            fixture.add_intervening_review(reviewed)
            tip = fixture.commit("persist scoped review provenance")
            return fixture, base, tip

        def decision_scope_gap() -> Tuple[PipelineRepository, str, str]:
            fixture = self.fixture()
            fixture.begin()
            base = fixture.git("rev-parse", "HEAD")
            fixture.write_intervening_issue(decision_scope=["OTHER/renamed.md"])
            fixture.commit("introduce narrowly authorized record")
            (fixture.root / "OTHER").mkdir(exist_ok=True)
            (fixture.root / "OTHER" / "amendment.md").write_text("outside the decision scope\n", encoding="utf-8")
            reviewed = fixture.commit("separately scoped substantive amendment")
            fixture.add_intervening_review(reviewed)
            tip = fixture.commit("persist scoped review provenance")
            return fixture, base, tip

        def review_scope_gap() -> Tuple[PipelineRepository, str, str]:
            fixture = self.fixture()
            fixture.begin()
            base = fixture.git("rev-parse", "HEAD")
            fixture.write_intervening_issue()
            fixture.commit("introduce separate issue record")
            (fixture.root / "OTHER").mkdir(exist_ok=True)
            (fixture.root / "OTHER" / "amendment.md").write_text("outside the review scope\n", encoding="utf-8")
            reviewed = fixture.commit("separately scoped substantive amendment")
            fixture.add_intervening_review(reviewed, scope=["OTHER/renamed.md"])
            tip = fixture.commit("persist narrowly scoped review")
            return fixture, base, tip

        for name, build in (
            ("superseded_decision", superseded),
            ("decision_scope_gap", decision_scope_gap),
            ("review_scope_gap", review_scope_gap),
        ):
            with self.subTest(case=name):
                fixture, base, tip = build()
                fixture.add_registry([self.registry_entry(base, tip)])
                target = fixture.make_target()
                before = fixture.issue_path().read_bytes()
                result = fixture.submit(target)
                self.assertEqual(result.returncode, 1, result.stderr)
                self.assertIn("AEP-PIPE-SCOPE", result.stderr)
                self.assertEqual(before, fixture.issue_path().read_bytes())
                self.assertEqual(fixture.state()["state"], "IN_PROGRESS")
                self.assertEqual(list((fixture.root / "EVIDENCE").iterdir()), [])

    def test_intervening_migration_cannot_manufacture_authority_or_acceptance(self) -> None:
        # Round-4 review variants: a later machine migration may only project
        # facts the historical anchor itself durably records — decision effect,
        # authorized scope, reviewed scope, disposition, and finding count —
        # and the current narrative must never expressly contradict the machine
        # record's claimed scope or satisfaction, for either review class.
        shared = "OTHER/amendment.md"
        body = "human:fixture-owner approved this separate authority record."

        def bounds(kind: str) -> Tuple[str, str]:
            if kind == "decision":
                return pipeline.DECISION_BLOCK_BEGIN, pipeline.DECISION_BLOCK_END
            return pipeline.REVIEW_BLOCK_BEGIN, pipeline.REVIEW_BLOCK_END

        def extract_block(text: str, kind: str) -> Tuple[Dict[str, Any], str]:
            begin, end = bounds(kind)
            start = text.index(begin)
            finish = text.index(end, start) + len(end)
            chunk = text[start:finish]
            return json.loads(chunk.split("```json\n", 1)[1].split("\n```", 1)[0]), chunk

        def replace_block(text: str, kind: str, block: Dict[str, Any]) -> str:
            _old, chunk = extract_block(text, kind)
            begin, end = bounds(kind)
            encoded = begin + "\n```json\n" + json.dumps(block, indent=2) + "\n```\n" + end
            return text.replace(chunk, encoded, 1)

        def remove_block(text: str, kind: str) -> str:
            _block, chunk = extract_block(text, kind)
            return text.replace(chunk, "", 1)

        def run_case(case: str) -> Tuple[PipelineRepository, str, str, List[str]]:
            fixture = self.fixture()
            own = case in {
                "self_positive", "self_decision_declined", "self_unblock_denied", "legacy_self_pending_anchor",
            }
            legacy = case.startswith("legacy_")
            paths = [] if own else [shared]
            outside_anchor = None
            if case == "native_anchor_outside_range":
                fixture.write_intervening_issue(decision_scope=[shared])
                outside_anchor = fixture.commit("authority predates current attempt and range")
            fixture.begin()
            base = fixture.git("rev-parse", "HEAD")
            issue = fixture.root / INTERVENING_ISSUE
            scope = [] if own else [shared]
            if case in {"legacy_scope_widening", "legacy_review_scope_widening"}:
                paths.append("AGENTS.md")
                if case == "legacy_review_scope_widening":
                    scope.append("AGENTS.md")
            fixture.write_intervening_issue(review="SELF" if own else "INDEPENDENT", decision_scope=scope)
            text = issue.read_text(encoding="utf-8")
            replacements = {
                "legacy_scope_widening":
                    "human:fixture-owner approved ONLY OTHER/amendment.md. AGENTS.md is expressly NOT authorized.",
                "legacy_pending_authority":
                    "human:fixture-owner has NOT approved this request; authorization is pending.",
                "legacy_self_pending_anchor":
                    "human:fixture-owner has NOT approved this request; authorization is pending.",
                "native_decision_prose_scope_conflict":
                    "human:fixture-owner approved only this record. OTHER/amendment.md is expressly NOT authorized.",
                "native_independent_pending":
                    "human:fixture-owner has NOT approved; substantive authorization is pending.",
                "self_decision_declined":
                    "human:fixture-owner declined the request to mark this record approved.",
                "native_bounded_exclusion_positive":
                    "human:fixture-owner approved ONLY OTHER/amendment.md and this issue; "
                    "AGENTS.md and all current-attempt-owned work are expressly NOT authorized here.",
            }
            if case in replacements:
                text = text.replace(body, replacements[case])
            if case == "native_independent_unblock_pending":
                text = text.replace(
                    "SATISFIED - owner decision recorded in this issue", "PENDING - owner decision is unresolved"
                )
            if case == "self_unblock_denied":
                text = text.replace(
                    "SATISFIED - owner decision recorded in this issue", "SATISFIED - approval was denied"
                )
            if case == "native_independent_unblock_duplicate":
                text += "\n- **Unblock condition:** `PENDING - authority unresolved`\n"
            decision, _chunk = extract_block(text, "decision")
            if case == "invalid_utc":
                decision["decided_utc"] = "2026-99-99T99:99:99Z"
                text = text.replace("2026-08-14T03:10:00Z", decision["decided_utc"])
                text = replace_block(text, "decision", decision)
            if legacy:
                text = remove_block(text, "decision")
            issue.write_text(text, encoding="utf-8")
            if case == "legacy_positive":
                text = text.replace(body, "human:fixture-owner approved the fixture text in OTHER/amendment.md.")
                issue.write_text(text)
            anchor = outside_anchor or fixture.commit("separate owner record before substantive work")
            if not own:
                for name in paths:
                    target_path = fixture.root / name
                    target_path.parent.mkdir(parents=True, exist_ok=True)
                    target_path.write_text("substantive bytes for " + name + "\n", encoding="utf-8")
                reviewed = fixture.commit("substantive change after claimed authority")
                fixture.add_intervening_review(reviewed, scope=paths)
                text = issue.read_text(encoding="utf-8")
                if case == "legacy_positive":
                    text = text.replace("- **Reviewed immutable state:**",
                                        "- **Scope:** Fixture text in OTHER/amendment.md.\n- **Reviewed immutable state:**")
                if case in {"legacy_scope_widening", "legacy_review_scope_widening"}:
                    text = text.replace(
                        "- **Reviewed immutable state:**",
                        "- **Scope:** ONLY OTHER/amendment.md. AGENTS.md is NOT reviewed.\n- **Reviewed immutable state:**",
                    )
                if case == "native_review_prose_scope_conflict":
                    text = text.replace(
                        "- **Reviewed immutable state:**",
                        "- **Scope:** Record-only review; OTHER/amendment.md is expressly NOT reviewed.\n"
                        "- **Reviewed immutable state:**",
                    )
                if case == "native_bounded_exclusion_positive":
                    text = text.replace(
                        "- **Reviewed immutable state:**",
                        "- **Scope:** Only OTHER/amendment.md and this issue; "
                        "AGENTS.md and other attempt changes are NOT reviewed.\n- **Reviewed immutable state:**",
                    )
                if case == "legacy_review_open_findings":
                    text = text.replace("**0**.", "**1**.")
                if case == "legacy_review_negated_approval":
                    text = text.replace("**APPROVED**.", "**CHANGES_REQUIRED**. NOT APPROVED.")
                if legacy:
                    text = remove_block(text, "review")
                issue.write_text(text, encoding="utf-8")
                review_anchor = fixture.commit("record separate review")
                tip = review_anchor
            else:
                reviewed = anchor
                review_anchor = None
                tip = anchor
            if legacy:
                # Recreate the machine projection only; no historical commit is
                # edited. Adverse cases intentionally assert facts absent at
                # the claimed historical anchors. The gate must detect it.
                original_text = issue.read_text(encoding="utf-8")
                fixture.write_intervening_issue(
                    review="SELF" if own else "INDEPENDENT", decision_scope=paths, decision_recorded=anchor
                )
                _decision, decision_chunk = extract_block(issue.read_text(encoding="utf-8"), "decision")
                review_chunk = ""
                if not own:
                    fixture.add_intervening_review(reviewed, scope=paths, recorded=review_anchor)
                    _review, review_chunk = extract_block(issue.read_text(encoding="utf-8"), "review")
                text = original_text.replace(
                    "\n## Independent review rounds", "\n" + decision_chunk + "\n\n## Independent review rounds", 1
                )
                if not own:
                    text = text.replace("\n## Blocker", "\n" + review_chunk + "\n\n## Blocker", 1)
                if case in {"legacy_pending_authority", "legacy_self_pending_anchor"}:
                    text = text.replace(
                        "human:fixture-owner has NOT approved this request; authorization is pending.", body
                    )
                if case == "legacy_review_open_findings":
                    text = text.replace("**1**.", "**0**.")
                if case == "legacy_review_negated_approval":
                    text = text.replace("**CHANGES_REQUIRED**. NOT APPROVED.", "**APPROVED**.")
                issue.write_text(text, encoding="utf-8")
                tip = fixture.commit("later machine migration claiming historical authority and acceptance")
            else:
                text = issue.read_text(encoding="utf-8")
                if case == "duplicate_end_marker":
                    text = text.replace(
                        pipeline.DECISION_BLOCK_END, pipeline.DECISION_BLOCK_END + " " + pipeline.DECISION_BLOCK_END
                    )
                if text != issue.read_text(encoding="utf-8"):
                    issue.write_text(text, encoding="utf-8")
                    tip = fixture.commit("reviewer adversarial record variant")
            return fixture, base, tip, paths

        expectations = {
            "native_positive": (0, ""),
            "legacy_positive": (0, ""),
            "self_positive": (0, ""),
            "native_anchor_outside_range": (0, ""),
            "native_bounded_exclusion_positive": (0, ""),
            "legacy_scope_widening": (1, "AEP-PIPE-SCOPE"),
            "legacy_pending_authority": (1, "AEP-PIPE-SCOPE"),
            "native_decision_prose_scope_conflict": (1, "AEP-PIPE-SCOPE"),
            "native_independent_pending": (1, "AEP-PIPE-SCOPE"),
            "native_independent_unblock_pending": (1, "AEP-PIPE-SCOPE"),
            "native_independent_unblock_duplicate": (1, "AEP-PIPE-SCOPE"),
            "legacy_review_scope_widening": (1, "AEP-PIPE-SCOPE"),
            "legacy_review_open_findings": (1, "AEP-PIPE-SCOPE"),
            "legacy_review_negated_approval": (2, "AEP-PIPE-REVIEW"),
            "native_review_prose_scope_conflict": (1, "AEP-PIPE-SCOPE"),
            "legacy_self_pending_anchor": (1, "AEP-PIPE-SCOPE"),
            "self_decision_declined": (1, "AEP-PIPE-SCOPE"),
            "self_unblock_denied": (1, "AEP-PIPE-SCOPE"),
            "duplicate_end_marker": (2, "AEP-PIPE-SCHEMA"),
            "invalid_utc": (2, "AEP-PIPE-SCHEMA"),
        }
        for case, (code, token) in expectations.items():
            with self.subTest(case=case):
                fixture, base, tip, paths = run_case(case)
                if code == 0 and paths:
                    fixture.record_fixture_attribution(base, tip, paths)
                fixture.add_registry([self.registry_entry(base, tip, paths=paths)])
                target = fixture.make_target()
                before = fixture.issue_path().read_bytes()
                result = fixture.submit(target)
                if code == 0:
                    self.assertEqual(result.returncode, 0, result.stderr)
                    self.assertEqual(fixture.state()["state"], "AWAITING_PEER_REVIEW")
                    continue
                self.assertEqual(result.returncode, code, result.stderr)
                self.assertIn(token, result.stderr)
                self.assertEqual(before, fixture.issue_path().read_bytes())
                self.assertEqual(fixture.state()["state"], "IN_PROGRESS")
                self.assertEqual(list((fixture.root / "EVIDENCE").iterdir()), [])

    def test_malformed_intervening_registry_fails_closed(self) -> None:
        def bad_schema(fixture: PipelineRepository, base: str, tip: str) -> None:
            fixture.add_registry([self.registry_entry(base, tip)], schema="aep-intervening-authority/v1")

        def entries_not_list(fixture: PipelineRepository, base: str, tip: str) -> None:
            fixture.add_registry({"issue": INTERVENING_ISSUE})

        def extra_entry_key(fixture: PipelineRepository, base: str, tip: str) -> None:
            entry = self.registry_entry(base, tip)
            entry["unexpected"] = "field"
            fixture.add_registry([entry])

        def missing_entry_key(fixture: PipelineRepository, base: str, tip: str) -> None:
            entry = self.registry_entry(base, tip)
            del entry["recorded_by"]
            fixture.add_registry([entry])

        def missing_paths_key(fixture: PipelineRepository, base: str, tip: str) -> None:
            entry = self.registry_entry(base, tip)
            del entry["paths"]
            fixture.add_registry([entry])

        def paths_not_list(fixture: PipelineRepository, base: str, tip: str) -> None:
            entry = self.registry_entry(base, tip)
            entry["paths"] = "OTHER/"
            fixture.add_registry([entry])

        def duplicate_paths(fixture: PipelineRepository, base: str, tip: str) -> None:
            fixture.add_registry([self.registry_entry(base, tip, paths=("OTHER/amendment.md", "OTHER/amendment.md"))])

        def escaping_path(fixture: PipelineRepository, base: str, tip: str) -> None:
            fixture.add_registry([self.registry_entry(base, tip, paths=("../outside.md",))])

        def null_registry(fixture: PipelineRepository, base: str, tip: str) -> None:
            fixture.add_registry([self.registry_entry(base, tip)])
            path = fixture.issue_path()
            text = path.read_text(encoding="utf-8")
            begin = text.index(pipeline.INTERVENING_BEGIN) + len(pipeline.INTERVENING_BEGIN)
            end = text.index(pipeline.INTERVENING_END, begin)
            path.write_text(text[:begin] + "\n```json\nnull\n```\n" + text[end:], encoding="utf-8")

        def short_revision(fixture: PipelineRepository, base: str, tip: str) -> None:
            fixture.add_registry([self.registry_entry(base[:12], tip)])

        def bad_recorded_by(fixture: PipelineRepository, base: str, tip: str) -> None:
            entry = self.registry_entry(base, tip)
            entry["recorded_by"] = "not a label!!"
            fixture.add_registry([entry])

        def bad_recorded_utc(fixture: PipelineRepository, base: str, tip: str) -> None:
            entry = self.registry_entry(base, tip)
            entry["recorded_utc"] = "yesterday"
            fixture.add_registry([entry])

        mutations = [
            bad_schema, entries_not_list, extra_entry_key, missing_entry_key, missing_paths_key,
            paths_not_list, duplicate_paths, escaping_path, null_registry,
            short_revision, bad_recorded_by, bad_recorded_utc,
        ]
        expected_tokens = {"escaping_path": "AEP-PIPE-SCOPE"}
        for mutate in mutations:
            with self.subTest(mutation=mutate.__name__):
                fixture, base, _reviewed, tip = self.intervening_fixture()
                mutate(fixture, base, tip)
                target = fixture.make_target()
                before = fixture.issue_path().read_bytes()
                result = fixture.submit(target)
                self.assertEqual(result.returncode, 2, result.stderr)
                self.assertIn(expected_tokens.get(mutate.__name__, "AEP-PIPE-SCHEMA"), result.stderr)
                self.assertEqual(before, fixture.issue_path().read_bytes())

    def test_present_registry_is_validated_even_when_target_is_in_scope(self) -> None:
        # Review round-1 R4: an in-scope submission must not skip registry
        # validation; malformed, null, or unverifiable registries refuse.
        def malformed(fixture: PipelineRepository) -> Tuple[int, str]:
            fixture.add_registry([], schema="aep-intervening-authority/v1")
            return 2, "AEP-PIPE-SCHEMA"

        def null_block(fixture: PipelineRepository) -> Tuple[int, str]:
            fixture.add_registry([])
            path = fixture.issue_path()
            text = path.read_text(encoding="utf-8")
            begin = text.index(pipeline.INTERVENING_BEGIN) + len(pipeline.INTERVENING_BEGIN)
            end = text.index(pipeline.INTERVENING_END, begin)
            path.write_text(text[:begin] + "\n```json\nnull\n```\n" + text[end:], encoding="utf-8")
            return 2, "AEP-PIPE-SCHEMA"

        def unverifiable(fixture: PipelineRepository) -> Tuple[int, str]:
            fixture.add_registry([
                self.registry_entry(
                    fixture.git("rev-parse", "HEAD"), fixture.git("rev-parse", "HEAD"),
                    issue="ISSUES/ISSUE-20260814T030051Z-missing.md", paths=[],
                )
            ])
            return 2, "AEP-PIPE-IO"

        for name, mutate in (("malformed", malformed), ("null", null_block), ("unverifiable", unverifiable)):
            with self.subTest(case=name):
                fixture = self.fixture()
                fixture.begin()
                code, token = mutate(fixture)
                target = fixture.make_target()
                before = fixture.issue_path().read_bytes()
                result = fixture.submit(target)
                self.assertEqual(result.returncode, code, result.stderr)
                self.assertIn(token, result.stderr)
                self.assertEqual(before, fixture.issue_path().read_bytes())
                self.assertEqual(fixture.state()["state"], "IN_PROGRESS")

    def test_failed_check_preserves_evidence_without_advancing(self) -> None:
        fixture = self.fixture(failing_check=True)
        fixture.begin()
        target = fixture.make_target()
        before = fixture.issue_path().read_bytes()
        result = fixture.submit(target)
        self.assertEqual(result.returncode, 1)
        self.assertIn("AEP-PIPE-VERIFY", result.stderr)
        self.assertEqual(before, fixture.issue_path().read_bytes())
        evidence_paths = list((fixture.root / "EVIDENCE").glob("*.json"))
        self.assertEqual(len(evidence_paths), 1)
        self.assertEqual(json.loads(evidence_paths[0].read_text(encoding="utf-8"))["result"], "FAIL")
        self.assertEqual(fixture.state()["state"], "IN_PROGRESS")

    def test_repository_mutations_fail_with_evidence_without_advancing(self) -> None:
        cases = (
            (
                "untracked",
                [sys.executable, "-c", "from pathlib import Path; Path('work/check-side-effect.txt').write_text('changed\\n')"],
                "worktree-clean",
            ),
            (
                "ignored",
                [sys.executable, "-c", "from pathlib import Path; Path('.DS_Store').write_text('ignored\\n')"],
                "worktree-clean",
            ),
            (
                "head",
                ["git", "commit", "--allow-empty", "-m", "accepted-check-side-effect"],
                "head-unchanged",
            ),
            (
                "authority bytes",
                [
                    sys.executable,
                    "-c",
                    "from pathlib import Path; import subprocess; p=Path('PROJECT_SPEC.md'); p.write_text(p.read_text()+'\\n'); subprocess.run(['git','update-index','--skip-worktree','PROJECT_SPEC.md'],check=True)",
                ],
                "authority-source-unchanged",
            ),
            (
                "issue bytes",
                [],
                "issue-source-unchanged",
            ),
        )
        for label, argv, expected_failure in cases:
            with self.subTest(case=label):
                fixture = PipelineRepository()
                try:
                    if label == "ignored":
                        (fixture.root / ".gitignore").write_text(".DS_Store\n__pycache__/\n", encoding="utf-8")
                    if label == "issue bytes":
                        issue = fixture.milestones[0]["issue"]
                        argv = [
                            sys.executable,
                            "-c",
                            "from pathlib import Path; import subprocess; p=Path({!r}); p.write_text(p.read_text()+'\\n'); subprocess.run(['git','update-index','--skip-worktree',{!r}],check=True)".format(issue, issue),
                        ]
                    fixture.configure_check(argv)
                    fixture.begin()
                    target = fixture.make_target()
                    result = fixture.submit(target)
                    self.assertEqual(result.returncode, 1, result.stderr)
                    self.assertIn("AEP-PIPE-VERIFY", result.stderr)
                    self.assertEqual(fixture.state()["state"], "IN_PROGRESS")
                    evidence = fixture.failure_evidence()
                    self.assertEqual(evidence["result"], "FAIL")
                    postconditions = {item["id"]: item["result"] for item in evidence["repository_postconditions"]}
                    self.assertEqual(postconditions[expected_failure], "FAIL")
                    self.assertEqual(
                        list(postconditions),
                        ["head-unchanged", "worktree-clean", "authority-source-unchanged", "issue-source-unchanged"],
                    )
                finally:
                    fixture.cleanup()

    def test_review_submission_refuses_preexisting_ignored_artifact(self) -> None:
        fixture = self.fixture()
        (fixture.root / ".gitignore").write_text(".DS_Store\n", encoding="utf-8")
        fixture.commit("ignore local metadata")
        fixture.begin()
        target = fixture.make_target()
        issue_before = fixture.issue_path().read_bytes()
        (fixture.root / ".DS_Store").write_text("preexisting ignored metadata\n", encoding="utf-8")
        result = fixture.submit(target)
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertIn("AEP-PIPE-GIT", result.stderr)
        self.assertIn(".DS_Store", result.stderr)
        self.assertEqual(issue_before, fixture.issue_path().read_bytes())
        self.assertEqual(list((fixture.root / "EVIDENCE").iterdir()), [])
        self.assertEqual(fixture.state()["state"], "IN_PROGRESS")

    def test_evidence_directory_must_be_an_owned_real_directory(self) -> None:
        for case in ("missing", "regular", "symlink"):
            with self.subTest(case=case):
                fixture = PipelineRepository()
                try:
                    evidence = fixture.root / "EVIDENCE"
                    evidence.rmdir()
                    outside = Path(fixture.temporary.name) / "outside evidence"
                    outside.mkdir()
                    if case == "regular":
                        evidence.write_text("not a directory\n", encoding="utf-8")
                    elif case == "symlink":
                        try:
                            evidence.symlink_to(outside, target_is_directory=True)
                        except OSError as error:
                            self.skipTest("symlinks unavailable: {}".format(error))
                    before = self.snapshot(fixture.root)
                    result = fixture.run("status")
                    self.assertEqual(result.returncode, 2, result.stderr)
                    self.assertIn("AEP-PIPE-", result.stderr)
                    self.assertEqual(before, self.snapshot(fixture.root))
                    self.assertEqual(list(outside.iterdir()), [])
                finally:
                    fixture.cleanup()

    def test_transition_time_evidence_symlink_is_rejected_before_write(self) -> None:
        fixture = self.fixture()
        outside = Path(fixture.temporary.name) / "outside transition evidence"
        outside.mkdir()
        command = (
            "from pathlib import Path; "
            "p=Path('EVIDENCE'); p.rmdir(); p.symlink_to(Path({!r}), target_is_directory=True)"
        ).format(str(outside))
        fixture.configure_check([sys.executable, "-c", command])
        fixture.begin()
        target = fixture.make_target()
        before_issue = fixture.issue_path().read_bytes()
        result = fixture.submit(target)
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertIn("AEP-PIPE-SCOPE", result.stderr)
        self.assertEqual(before_issue, fixture.issue_path().read_bytes())
        self.assertEqual(fixture.state()["state"], "IN_PROGRESS")
        self.assertEqual(list(outside.iterdir()), [])

    def test_generated_issue_markdown_keeps_tables_and_headings_separated(self) -> None:
        fixture = self.fixture()
        issue = fixture.issue_path()
        text = issue.read_text(encoding="utf-8")
        text = text.replace(
            "|---|---|---|---|---|\n| `2026-08-14T03:00:00Z`",
            "|---|---|---|---|---|\n\n| `2026-08-14T03:00:00Z`",
        )
        issue.write_text(text, encoding="utf-8")
        fixture.commit("legacy split table")
        fixture.begin()
        target = fixture.make_target()
        result = fixture.submit(target)
        self.assertEqual(result.returncode, 0, result.stderr)
        updated = issue.read_text(encoding="utf-8")
        activity = updated.split("## Activity history\n", 1)[1].split("\n## Closure checklist", 1)[0]
        self.assertNotIn("\n\n|", activity)
        self.assertTrue(all(not line or line.startswith("|") for line in activity.splitlines()))
        self.assertIn("| `agent:implementor` | `IMPLEMENTING` | `REVIEW` |", activity)
        self.assertIn("\n\n## Closure checklist", updated)
        verification = updated.split("## Verification\n", 1)[1].split("\n## Pipeline state", 1)[0]
        self.assertIn("**Pipeline verification", verification)
        self.assertIn("\n\n## Pipeline state", updated)

    def test_unavailable_and_timed_out_checks_are_failures_with_evidence(self) -> None:
        cases = (
            (["aep-command-that-does-not-exist"], 10, "FileNotFoundError"),
            ([sys.executable, "-c", "import time; time.sleep(2)"], 1, None),
        )
        for argv, timeout, expected_stderr in cases:
            with self.subTest(argv=argv):
                fixture = PipelineRepository()
                try:
                    fixture.configure_check(argv, timeout)
                    fixture.begin()
                    target = fixture.make_target()
                    before = fixture.issue_path().read_bytes()
                    result = fixture.submit(target)
                    self.assertEqual(result.returncode, 1)
                    self.assertEqual(before, fixture.issue_path().read_bytes())
                    records = list((fixture.root / "EVIDENCE").glob("*.json"))
                    self.assertEqual(len(records), 1)
                    payload = json.loads(records[0].read_text(encoding="utf-8"))
                    self.assertEqual(payload["result"], "FAIL")
                    check = payload["checks"][0]
                    if expected_stderr is None:
                        self.assertTrue(check["timed_out"])
                    else:
                        self.assertIn(expected_stderr, check["stderr"])
                finally:
                    fixture.cleanup()

    def test_tampered_evidence_reference_fails_status(self) -> None:
        fixture = self.fixture()
        fixture.begin()
        target = fixture.make_target()
        self.assertEqual(fixture.submit(target).returncode, 0)
        state = fixture.state()
        evidence = fixture.root / state["verification_evidence"][0]
        payload = json.loads(evidence.read_text(encoding="utf-8"))
        payload["result"] = "FAIL"
        evidence.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
        before = self.snapshot(fixture.root)
        status = fixture.run("status")
        self.assertEqual(status.returncode, 1)
        self.assertIn("AEP-PIPE-STATE", status.stderr)
        self.assertEqual(before, self.snapshot(fixture.root))

    def test_review_gate_rejects_identity_target_vocabulary_and_material_mismatch(self) -> None:
        cases: Sequence[Tuple[str, str, int, str, str]] = (
            ("same reviewer", "APPROVED", 0, "agent:implementor", "same"),
            ("wrong target", "APPROVED", 0, "agent:reviewer", "wrong"),
            ("informal", "APPROVED WITH FINDINGS", 0, "agent:reviewer", "same"),
            ("material approved", "APPROVED", 1, "agent:reviewer", "same"),
            ("blocked", "BLOCKED", 0, "agent:reviewer", "same"),
        )
        for label, disposition, material, reviewer, target_mode in cases:
            with self.subTest(case=label):
                fixture = PipelineRepository()
                try:
                    fixture.begin()
                    target = fixture.make_target()
                    self.assertEqual(fixture.submit(target).returncode, 0)
                    fixture.commit("handoff")
                    review_target = "0" * 40 if target_mode == "wrong" else target
                    fixture.add_review(review_target, disposition, material, reviewer=reviewer)
                    fixture.commit("review")
                    before = fixture.issue_path().read_bytes()
                    result = fixture.run(
                        "transition", "--milestone", fixture.milestones[0]["id"],
                        "--actor", "agent:coordinator", "--to", "ACCEPTED",
                    )
                    self.assertNotEqual(result.returncode, 0)
                    self.assertIn("AEP-PIPE-REVIEW", result.stderr)
                    self.assertEqual(before, fixture.issue_path().read_bytes())
                finally:
                    fixture.cleanup()

    def test_unchecked_closure_prevents_acceptance(self) -> None:
        fixture = self.fixture()
        fixture.begin()
        target = fixture.make_target()
        self.assertEqual(fixture.submit(target).returncode, 0)
        fixture.commit("handoff")
        fixture.add_review(target, "APPROVED", 0)
        path = fixture.issue_path()
        path.write_text(path.read_text(encoding="utf-8").replace("- [x] Change is recorded.", "- [ ] Change is recorded."), encoding="utf-8")
        fixture.commit("review incomplete closure")
        result = fixture.run(
            "transition", "--milestone", fixture.milestones[0]["id"],
            "--actor", "agent:coordinator", "--to", "ACCEPTED",
        )
        self.assertEqual(result.returncode, 1)
        self.assertIn("closure checklist", result.stderr)

    def test_post_target_implementation_drift_prevents_acceptance(self) -> None:
        fixture = self.fixture()
        fixture.begin()
        target = fixture.make_target()
        self.assertEqual(fixture.submit(target).returncode, 0)
        fixture.commit("handoff")
        fixture.add_review(target, "APPROVED", 0)
        (fixture.root / "work" / "milestone-1.txt").write_text("drift\n", encoding="utf-8")
        fixture.commit("unreviewed drift")
        result = fixture.run(
            "transition", "--milestone", fixture.milestones[0]["id"],
            "--actor", "agent:coordinator", "--to", "ACCEPTED",
        )
        self.assertEqual(result.returncode, 1)
        self.assertIn("implementation changed after reviewed target", result.stderr)

    def test_human_escalation_requires_durable_human_blocker(self) -> None:
        fixture = self.fixture()
        missing = fixture.run(
            "transition", "--milestone", fixture.milestones[0]["id"],
            "--actor", "agent:implementor", "--to", "BLOCKED_HUMAN_AUTHORITY",
            "--blocker-issue", "ISSUES/missing.md",
        )
        self.assertNotEqual(missing.returncode, 0)
        success = fixture.run(
            "transition", "--milestone", fixture.milestones[0]["id"],
            "--actor", "agent:implementor", "--to", "BLOCKED_HUMAN_AUTHORITY",
            "--blocker-issue", "ISSUES/ISSUE-20260814T030099Z-human-blocker.md",
        )
        self.assertEqual(success.returncode, 0, success.stderr)
        self.assertEqual(fixture.state()["state"], "BLOCKED_HUMAN_AUTHORITY")
        self.assertIn("**Status:** `BLOCKED`", fixture.issue_path().read_text(encoding="utf-8"))

    def _enter_blocked(self, fixture: PipelineRepository) -> None:
        fixture.begin()
        fixture.commit("in progress")
        result = fixture.run(
            "transition", "--milestone", fixture.milestones[0]["id"],
            "--actor", "agent:implementor", "--to", "BLOCKED_HUMAN_AUTHORITY",
            "--blocker-issue", "ISSUES/ISSUE-20260814T030099Z-human-blocker.md",
        )
        if result.returncode != 0:
            raise AssertionError(result.stdout + result.stderr)
        fixture.commit("blocked")

    @staticmethod
    def _resolve_blocker(fixture: PipelineRepository) -> None:
        path = fixture.root / "ISSUES" / "ISSUE-20260814T030099Z-human-blocker.md"
        text = path.read_text(encoding="utf-8")
        path.write_text(text.replace("- **Status:** `BLOCKED`", "- **Status:** `OPEN`"), encoding="utf-8")
        fixture.commit("owner decision recorded")

    def test_blocked_resume_requires_recorded_owner_decision(self) -> None:
        fixture = self.fixture()
        self._enter_blocked(fixture)
        before = self.snapshot(fixture.root)
        unresolved = fixture.run(
            "transition", "--milestone", fixture.milestones[0]["id"],
            "--actor", "agent:implementor", "--to", "IN_PROGRESS",
            "--blocker-issue", "ISSUES/ISSUE-20260814T030099Z-human-blocker.md",
        )
        self.assertEqual(unresolved.returncode, 1)
        self.assertIn("AEP-PIPE-BLOCKER", unresolved.stderr)
        self.assertEqual(before, self.snapshot(fixture.root))
        self._resolve_blocker(fixture)
        resumed = fixture.run(
            "transition", "--milestone", fixture.milestones[0]["id"],
            "--actor", "agent:implementor", "--to", "IN_PROGRESS",
            "--blocker-issue", "ISSUES/ISSUE-20260814T030099Z-human-blocker.md",
        )
        self.assertEqual(resumed.returncode, 0, resumed.stderr)
        state = fixture.state()
        self.assertEqual(state["state"], "IN_PROGRESS")
        self.assertEqual(state["attempt"], 1)
        self.assertEqual(state["implementor"], "agent:implementor")
        self.assertIn("ISSUE-20260814T030099Z-human-blocker.md", state["events"][-1]["reason"])
        text = fixture.issue_path().read_text(encoding="utf-8")
        self.assertIn("**Status:** `IMPLEMENTING`", text)
        self.assertIn("- **Blocked from:** `NOT BLOCKED`", text)
        self.assertIn("- **Unblock condition:** `NONE`", text)

    def test_blocked_resume_requires_entry_blocker_and_clean_tree(self) -> None:
        fixture = self.fixture()
        self._enter_blocked(fixture)
        self._resolve_blocker(fixture)
        missing_flag = fixture.run(
            "transition", "--milestone", fixture.milestones[0]["id"],
            "--actor", "agent:implementor", "--to", "IN_PROGRESS",
        )
        self.assertEqual(missing_flag.returncode, 2)
        self.assertIn("AEP-PIPE-CLI", missing_flag.stderr)
        other = fixture.root / "ISSUES" / "ISSUE-20260814T030098Z-other.md"
        other.write_text(
            "# Other\n\n## Metadata\n\n- **Status:** `OPEN`\n- **Authority:** `HUMAN`\n\n"
            "## Blocker\n\n- **Unblock condition:** `Owner decided.`\n",
            encoding="utf-8",
        )
        fixture.commit("other resolved issue")
        mismatch = fixture.run(
            "transition", "--milestone", fixture.milestones[0]["id"],
            "--actor", "agent:implementor", "--to", "IN_PROGRESS",
            "--blocker-issue", "ISSUES/ISSUE-20260814T030098Z-other.md",
        )
        self.assertEqual(mismatch.returncode, 1)
        self.assertIn("does not match the recorded entry blocker", mismatch.stderr)
        (fixture.root / "work" / "dirty.txt").write_text("dirty\n", encoding="utf-8")
        dirty = fixture.run(
            "transition", "--milestone", fixture.milestones[0]["id"],
            "--actor", "agent:implementor", "--to", "IN_PROGRESS",
            "--blocker-issue", "ISSUES/ISSUE-20260814T030099Z-human-blocker.md",
        )
        self.assertEqual(dirty.returncode, 1)
        self.assertIn("AEP-PIPE-GIT", dirty.stderr)
        fixture.commit("clean again")
        resumed = fixture.run(
            "transition", "--milestone", fixture.milestones[0]["id"],
            "--actor", "agent:implementor", "--to", "IN_PROGRESS",
            "--blocker-issue", "ISSUES/ISSUE-20260814T030099Z-human-blocker.md",
        )
        self.assertEqual(resumed.returncode, 0, resumed.stderr)
        self.assertEqual(fixture.state()["state"], "IN_PROGRESS")

    def test_blocker_flag_rejected_for_ordinary_in_progress(self) -> None:
        fixture = self.fixture()
        ready = fixture.run(
            "transition", "--milestone", fixture.milestones[0]["id"],
            "--actor", "agent:implementor", "--to", "READY",
        )
        self.assertEqual(ready.returncode, 0, ready.stderr)
        fixture.commit("ready")
        result = fixture.run(
            "transition", "--milestone", fixture.milestones[0]["id"],
            "--actor", "agent:implementor", "--to", "IN_PROGRESS",
            "--blocker-issue", "ISSUES/ISSUE-20260814T030099Z-human-blocker.md",
        )
        self.assertEqual(result.returncode, 2)
        self.assertIn("AEP-PIPE-CLI", result.stderr)
        self.assertEqual(fixture.state()["state"], "READY")

    def test_blocked_resume_still_rejects_blocked_target_states(self) -> None:
        fixture = self.fixture()
        self._enter_blocked(fixture)
        self._resolve_blocker(fixture)
        for target in ("READY", "AWAITING_PEER_REVIEW", "ACCEPTED", "CHANGES_REQUIRED"):
            with self.subTest(target=target):
                before = self.snapshot(fixture.root)
                result = fixture.run(
                    "transition", "--milestone", fixture.milestones[0]["id"],
                    "--actor", "agent:implementor", "--to", target,
                )
                self.assertEqual(result.returncode, 1)
                self.assertIn("AEP-PIPE-STATE", result.stderr)
                self.assertEqual(before, self.snapshot(fixture.root))

    def test_issue_conflict_is_detected_before_atomic_replacement(self) -> None:
        fixture = self.fixture()
        context = pipeline._load_context(fixture.root)
        milestone = context.milestones[0]
        path = fixture.issue_path()
        concurrent = path.read_text(encoding="utf-8") + "\nConcurrent note.\n"
        path.write_text(concurrent, encoding="utf-8")
        with self.assertRaises(pipeline.PipelineError) as raised:
            pipeline._commit_issue(context, milestone, context.issue_texts[milestone.milestone_id])
        self.assertEqual(raised.exception.rule_id, "AEP-PIPE-CONFLICT")
        self.assertEqual(path.read_text(encoding="utf-8"), concurrent)

    def test_invalid_transition_and_invocation_do_not_mutate(self) -> None:
        fixture = self.fixture()
        before = self.snapshot(fixture.root)
        invalid = fixture.run(
            "transition", "--milestone", fixture.milestones[0]["id"],
            "--actor", "agent:implementor", "--to", "ACCEPTED",
        )
        self.assertEqual(invalid.returncode, 1)
        self.assertEqual(before, self.snapshot(fixture.root))
        invocation = subprocess.run(
            [sys.executable, str(PIPELINE), "transition"],
            stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, check=False,
        )
        self.assertEqual(invocation.returncode, 2)
        self.assertIn("AEP-PIPE-CLI", invocation.stderr)


if __name__ == "__main__":
    unittest.main()
