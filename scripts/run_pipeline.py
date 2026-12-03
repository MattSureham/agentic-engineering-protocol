#!/usr/bin/env python3
"""Advance specification-authorized milestones through deterministic gates.

PROJECT_SPEC.md and accepted ADRs remain authoritative. This root-only helper
validates a narrow operational projection stored in an issue; it never creates
scope, performs review, commits, pushes, uses the network, or invokes agents.
"""

import argparse
import datetime as dt
import hashlib
import json
import os
import re
import stat
import subprocess
import sys
import tempfile
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path, PurePosixPath
from typing import Any, Dict, Iterable, List, Mapping, Optional, Sequence, Set, Tuple

from validate_protocol import validate_repository


CONTRACT_BEGIN = "<!-- AEP-AUTHORIZED-MILESTONES-V1:BEGIN -->"
CONTRACT_END = "<!-- AEP-AUTHORIZED-MILESTONES-V1:END -->"
STATE_BEGIN = "<!-- AEP-PIPELINE-STATE-V1:BEGIN -->"
STATE_END = "<!-- AEP-PIPELINE-STATE-V1:END -->"
INTERVENING_BEGIN = "<!-- AEP-INTERVENING-AUTHORITY-V1:BEGIN -->"
INTERVENING_END = "<!-- AEP-INTERVENING-AUTHORITY-V1:END -->"
DECISION_BLOCK_BEGIN = "<!-- AEP-AUTHORITY-DECISION-V1:BEGIN -->"
DECISION_BLOCK_END = "<!-- AEP-AUTHORITY-DECISION-V1:END -->"
REVIEW_BLOCK_BEGIN = "<!-- AEP-REVIEW-ROUND-V1:BEGIN -->"
REVIEW_BLOCK_END = "<!-- AEP-REVIEW-ROUND-V1:END -->"
CONTRACT_SCHEMA = "aep-authorized-milestones/v1"
STATE_SCHEMA = "aep-pipeline-state/v1"
STATUS_SCHEMA = "aep-pipeline-status/v1"
EVIDENCE_SCHEMA = "aep-pipeline-verification/v1"
INTERVENING_SCHEMA = "aep-intervening-authority/v2"
DECISION_BLOCK_SCHEMA = "aep-authority-decision/v1"
REVIEW_BLOCK_SCHEMA = "aep-review-round/v1"

CONTRACT_KEYS = {"schema", "milestones"}
MILESTONE_KEYS = {
    "id", "order", "title", "issue", "depends_on", "scope",
    "allowed_paths", "acceptance_checks", "review",
}
CHECK_KEYS = {"id", "argv", "timeout_seconds"}
STATE_KEYS = {
    "schema", "milestone_id", "authority_digest", "state", "attempt",
    "implementor", "base_revision", "target_revision",
    "verification_evidence", "review_references", "events",
}
EVENT_KEYS = {"sequence", "utc", "actor", "from", "to", "reason"}
INTERVENING_KEYS = {"schema", "entries"}
EFFECT_FIELDS = ("parent", "commit", "path", "old_blob", "new_blob", "old_mode", "new_mode", "change")
INTERVENING_ENTRY_KEYS = {"issue", "from", "to", "paths", "recorded_utc", "recorded_by"}
DECISION_BLOCK_KEYS = {
    "schema", "decision_id", "authority", "state", "scope", "unblock",
    "decided_utc", "decided_by", "recorded_commit",
}
REVIEW_BLOCK_KEYS = {
    "schema", "round_id", "round_utc", "reviewer", "target", "disposition",
    "open_material_findings", "scope", "recorded_commit",
}
DECISION_STATES = {"EFFECTIVE", "SUPERSEDED", "PENDING", "REJECTED"}
RECORD_KEEPING_PATHS = {"HANDOFF.md", "HUMAN_CHECKPOINT.md", "ROTATION_LOG.jsonl"}

STATES = {
    "AUTHORIZED", "READY", "IN_PROGRESS", "AWAITING_PEER_REVIEW",
    "CHANGES_REQUIRED", "ACCEPTED", "BLOCKED_HUMAN_AUTHORITY",
}
TRANSITIONS = {
    ("AUTHORIZED", "READY"),
    ("READY", "IN_PROGRESS"),
    ("IN_PROGRESS", "AWAITING_PEER_REVIEW"),
    ("AWAITING_PEER_REVIEW", "CHANGES_REQUIRED"),
    ("CHANGES_REQUIRED", "IN_PROGRESS"),
    ("AWAITING_PEER_REVIEW", "ACCEPTED"),
    ("BLOCKED_HUMAN_AUTHORITY", "IN_PROGRESS"),
}
ISSUE_STATUS = {
    "AUTHORIZED": "INVESTIGATING",
    "READY": "INVESTIGATING",
    "IN_PROGRESS": "IMPLEMENTING",
    "AWAITING_PEER_REVIEW": "REVIEW",
    "CHANGES_REQUIRED": "IMPLEMENTING",
    "ACCEPTED": "CLOSED",
    "BLOCKED_HUMAN_AUTHORITY": "BLOCKED",
}
DISPOSITIONS = {"APPROVED", "CHANGES_REQUIRED", "BLOCKED"}
FULL_REVISION_RE = re.compile(r"^[0-9a-f]{40}$")
UTC_RE = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$")
ACTOR_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9:._/@+-]{0,127}$")
METADATA_RE = re.compile(r"^- \*\*(?P<key>[^*]+):\*\*[ \t]+(?P<value>[^\n]+?)[ \t]*$", re.MULTILINE)
REVIEW_HEADING_RE = re.compile(r"^### (?P<utc>\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z) — (?P<reviewer>\S.*?)\s*$", re.MULTILINE)
# Referenced by the frozen reviewer harnesses under EVIDENCE/scope-attribution-review-round-*/;
# this module's own checks use DECISION_HEADING_RE/DECISION_HEADING_ANY_RE instead.
OWNER_DECISION_RE = re.compile(r"^### Owner decision recorded (?P<utc>\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z)[ \t]*$", re.MULTILINE)
FULL_REVISION_FIND_RE = re.compile(r"[0-9a-f]{40}")
DIGIT_RUN_RE = re.compile(r"\d+")
BOUNDED_REVISION_FIND_RE = re.compile(r"(?<![0-9a-f])[0-9a-f]{40}(?![0-9a-f])")
COUNT_FULL_RE = re.compile(r"[0-9]+")
FENCE_RE = re.compile(r"^\s*(`{3,}|~{3,})")
REVIEW_SECTION_RE = re.compile(r"^## Independent review rounds[ \t]*$", re.MULTILINE)
ANY_HEADING_RE = re.compile(r"^#{1,6} ", re.MULTILINE)
RESOLVED_ISSUE_STATUSES = {"OPEN", "INVESTIGATING", "IMPLEMENTING", "REVIEW", "CLOSED"}
DECISION_ATTRIBUTION_RE = re.compile(r"\bhuman:[A-Za-z0-9_.:-]+|Human technical owner\b")
DECISION_POSITIVE_RE = re.compile(r"\b(?:approved|authorized|authorised|granted|accepted|confirmed|ratified)\b", re.IGNORECASE)
DECISION_NEGATION_RE = re.compile(r"\bNOT\b")
DECISION_PENDING_RE = re.compile(
    r"\bnot\s+(?:approved|authorized|authorised|granted|accepted|confirmed|recorded|given|issued)\b"
    r"|\b(?:has|have)\s+not\b"
    r"|\bawaiting\b|\bpending\b"
    r"|\bno\s+(?:authorization|authorisation|approval|decision)\b"
    r"|\bwithout\s+(?:authorization|authorisation|approval)\b",
    re.IGNORECASE,
)
DECISION_CONTRACTION_RE = re.compile(
    r"\b(?:hasn|haven|hadn|isn|wasn|aren|weren|didn|doesn|don|wouldn|couldn|shouldn|won|can)['’]t\b",
    re.IGNORECASE,
)
DECISION_DECLINE_RE = re.compile(r"\bdeclin\w*|\bdeni(?:ed|es)\b|\bdeny\b", re.IGNORECASE)
DECISION_HEADING_ANY_RE = re.compile(r"^### Owner decision recorded(?:[ \t]|$)", re.MULTILINE)
DECISION_HEADING_RE = re.compile(
    r"^### Owner decision recorded (?P<utc>\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z)(?=[ \t]|$)",
    re.MULTILINE,
)
UNBLOCK_FIELD_RE = re.compile(r"^- \*\*Unblock condition:\*\*\s+(?P<value>\S[^\n]*?)\s*$", re.MULTILINE)
UNBLOCK_SATISFIED_RE = re.compile(r"^SATISFIED\b", re.IGNORECASE)
UNBLOCK_NEGATION_RE = re.compile(r"\b(?:false|unresolved|unmet|outstanding|never|denied|denies|deny)\b", re.IGNORECASE)
# Contradiction cross-checks between a machine scope claim and the narrative
# that supposedly records it: a clause naming a claimed path together with
# explicit exclusion language is a contrary record and must refuse, while a
# bounded decision that positively authorizes its claimed scope and excludes
# only other work in a separate clause remains legitimate. These are not
# authority sources — only the structured blocks are — they reject prose that
# contradicts the machine record it accompanies.
CLAUSE_SPLIT_RE = re.compile(r"(?<=[.!?;])\s+")
SCOPE_NEGATED_MENTION_RE = re.compile(r"\b(?:not|never)\b|\bexclud\w*|\bunauthoriz\w*|\bunapprov\w*", re.IGNORECASE)
# Decision-level ineffectiveness markers: the decision act itself is negated,
# unresolved, or declined. Scope-level exclusions ("X is NOT authorized")
# are judged against the claimed scope per clause instead, so a bounded
# authorization that excludes only non-claimed work is not refused.
DECISION_EFFECT_BLOCK_RE = re.compile(
    r"\bnot\s+(?:approved|accepted|confirmed|granted|ratified)\b"
    r"|\b(?:has|have)\s+not\b"
    r"|\bawaiting\b|\bpending\b"
    r"|\bno\s+(?:authorization|authorisation|approval|decision)\b"
    r"|\bwithout\s+(?:authorization|authorisation|approval)\b",
    re.IGNORECASE,
)
BLOCK_ID_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9:._-]{0,127}$")


class PipelineError(Exception):
    def __init__(self, rule_id: str, path: str, message: str, exit_code: int = 1) -> None:
        super().__init__(message)
        self.rule_id = rule_id
        self.path = path
        self.message = message
        self.exit_code = exit_code

    def render(self) -> str:
        return "ERROR {} {}: {}".format(self.rule_id, self.path, self.message)


class DuplicateJSONKey(ValueError):
    pass


@dataclass(frozen=True)
class Milestone:
    raw: Mapping[str, Any]
    digest: str

    @property
    def milestone_id(self) -> str:
        return str(self.raw["id"])

    @property
    def issue(self) -> str:
        return str(self.raw["issue"])


@dataclass
class Context:
    root: Path
    milestones: List[Milestone]
    states: Dict[str, Dict[str, Any]]
    issue_texts: Dict[str, str]
    specification_bytes: bytes
    issue_bytes: Dict[str, bytes]


@dataclass(frozen=True)
class ReviewRound:
    utc: str
    reviewer: str
    target: str
    material_findings: int
    disposition: str

    @property
    def reference_fragment(self) -> str:
        heading = "{} — {}".format(self.utc, self.reviewer).lower()
        return re.sub(r"[^a-z0-9 _-]", "", heading).replace(" ", "-")


class StableArgumentParser(argparse.ArgumentParser):
    def error(self, message: str) -> None:
        self.print_usage(sys.stderr)
        print("ERROR AEP-PIPE-CLI command: {}".format(message), file=sys.stderr)
        print("SUMMARY advanced=0 errors=1", file=sys.stderr)
        raise SystemExit(2)


def _utc_now() -> str:
    return dt.datetime.now(dt.timezone.utc).replace(microsecond=0).strftime("%Y-%m-%dT%H:%M:%SZ")


def _slug(value: str) -> str:
    result = re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")
    return result or "milestone"


def _pairs_no_duplicates(pairs: List[Tuple[str, Any]]) -> Dict[str, Any]:
    result: Dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise DuplicateJSONKey("duplicate JSON key {!r}".format(key))
        result[key] = value
    return result


def _json_load(text: str, path: str) -> Any:
    try:
        return json.loads(text, object_pairs_hook=_pairs_no_duplicates)
    except (json.JSONDecodeError, DuplicateJSONKey) as error:
        raise PipelineError("AEP-PIPE-SCHEMA", path, "invalid JSON: {}".format(error), 2)


def _extract_json_block(text: str, begin: str, end: str, path: str) -> Any:
    begin_count = text.count(begin)
    end_count = text.count(end)
    if begin_count != 1 or end_count != 1:
        raise PipelineError(
            "AEP-PIPE-SCHEMA", path,
            "expected exactly one marker pair; found begin={} end={}".format(begin_count, end_count),
            2,
        )
    start = text.index(begin) + len(begin)
    finish = text.index(end)
    if finish <= start:
        raise PipelineError("AEP-PIPE-SCHEMA", path, "marker order is invalid", 2)
    body = text[start:finish]
    match = re.fullmatch(r"\s*```json\n(?P<json>.*)\n```\s*", body, re.DOTALL)
    if match is None:
        raise PipelineError("AEP-PIPE-SCHEMA", path, "marked content must be one fenced json block", 2)
    return _json_load(match.group("json"), path)


def _read_bytes(path: Path, display: str) -> bytes:
    if path.is_symlink() or not path.is_file():
        raise PipelineError("AEP-PIPE-IO", display, "expected a regular non-symlink file", 2)
    try:
        return path.read_bytes()
    except OSError as error:
        raise PipelineError("AEP-PIPE-IO", display, "cannot read file: {}".format(error), 2)


def _read_text(path: Path, display: str) -> str:
    try:
        return _read_bytes(path, display).decode("utf-8")
    except UnicodeError as error:
        raise PipelineError("AEP-PIPE-IO", display, "cannot decode UTF-8 text: {}".format(error), 2)


def _metadata(text: str, path: str) -> Dict[str, str]:
    heading = text.find("## Metadata")
    next_heading = "\n## "
    heading_length = len("## Metadata")
    if heading < 0:
        heading = text.find("# Specification status")
        next_heading = "\n# "
        heading_length = len("# Specification status")
    if heading < 0:
        raise PipelineError("AEP-PIPE-SCHEMA", path, "metadata/status section is missing", 2)
    finish = text.find(next_heading, heading + heading_length)
    section = text[heading:] if finish < 0 else text[heading:finish]
    result: Dict[str, str] = {}
    for match in METADATA_RE.finditer(section):
        key = match.group("key")
        if key in result:
            raise PipelineError("AEP-PIPE-SCHEMA", path, "duplicate metadata field {!r}".format(key), 2)
        value = match.group("value").strip()
        quoted = re.fullmatch(r"`([^`]+)`", value)
        result[key] = quoted.group(1) if quoted else value
    return result


def _require_keys(value: Any, expected: Iterable[str], path: str, label: str) -> Mapping[str, Any]:
    if not isinstance(value, dict):
        raise PipelineError("AEP-PIPE-SCHEMA", path, "{} must be a JSON object".format(label), 2)
    found = set(value)
    wanted = set(expected)
    if found != wanted:
        raise PipelineError(
            "AEP-PIPE-SCHEMA", path,
            "{} keys differ: missing={} unexpected={}".format(
                label, sorted(wanted - found), sorted(found - wanted)
            ), 2,
        )
    return value


def _require_string(value: Any, path: str, label: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise PipelineError("AEP-PIPE-SCHEMA", path, "{} must be a nonempty string".format(label), 2)
    return value


def _require_string_list(value: Any, path: str, label: str, allow_empty: bool = True) -> List[str]:
    if not isinstance(value, list) or (not allow_empty and not value):
        raise PipelineError("AEP-PIPE-SCHEMA", path, "{} must be {}string array".format(label, "a nonempty " if not allow_empty else "a "), 2)
    for item in value:
        _require_string(item, path, label + " item")
    if len(set(value)) != len(value):
        raise PipelineError("AEP-PIPE-SCHEMA", path, "{} contains duplicate values".format(label), 2)
    return value


def _safe_relative(value: str, path: str, label: str, allow_directory: bool = False) -> str:
    _require_string(value, path, label)
    if (
        "\\" in value or value.startswith("/") or value.startswith("./")
        or "//" in value or "\x00" in value or re.match(r"^[A-Za-z]:", value)
        or any(ord(character) < 32 for character in value)
    ):
        raise PipelineError("AEP-PIPE-SCOPE", path, "{} is not a portable relative path: {!r}".format(label, value), 2)
    directory = value.endswith("/")
    if directory:
        value_for_parts = value[:-1]
        if not allow_directory:
            raise PipelineError("AEP-PIPE-SCOPE", path, "{} must name a file".format(label), 2)
    else:
        value_for_parts = value
    raw_parts = value_for_parts.split("/")
    if not value_for_parts or any(part in ("", ".", "..") for part in raw_parts):
        raise PipelineError("AEP-PIPE-SCOPE", path, "{} escapes or is ambiguous: {!r}".format(label, value), 2)
    return value


def _canonical_digest(value: Mapping[str, Any]) -> str:
    encoded = json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(encoded).hexdigest()


def _parse_contract_text(text: str, path: str) -> List[Milestone]:
    metadata = _metadata(text, path)
    if metadata.get("Status") != "ACCEPTED":
        raise PipelineError("AEP-PIPE-AUTH", path, "specification status is not ACCEPTED")
    contract = _require_keys(_extract_json_block(text, CONTRACT_BEGIN, CONTRACT_END, path), CONTRACT_KEYS, path, "contract")
    if contract["schema"] != CONTRACT_SCHEMA:
        raise PipelineError("AEP-PIPE-SCHEMA", path, "unsupported contract schema {!r}".format(contract["schema"]), 2)
    entries = contract["milestones"]
    if not isinstance(entries, list):
        raise PipelineError("AEP-PIPE-SCHEMA", path, "milestones must be an array", 2)

    milestones: List[Milestone] = []
    identifiers: set = set()
    orders: set = set()
    issues: set = set()
    for index, raw_value in enumerate(entries):
        label = "milestones[{}]".format(index)
        raw = _require_keys(raw_value, MILESTONE_KEYS, path, label)
        milestone_id = _require_string(raw["id"], path, label + ".id")
        if milestone_id in identifiers:
            raise PipelineError("AEP-PIPE-SCHEMA", path, "duplicate milestone id {!r}".format(milestone_id), 2)
        identifiers.add(milestone_id)
        order = raw["order"]
        if not isinstance(order, int) or isinstance(order, bool) or order < 1 or order in orders:
            raise PipelineError("AEP-PIPE-SCHEMA", path, "milestone order must be a unique positive integer", 2)
        orders.add(order)
        _require_string(raw["title"], path, label + ".title")
        issue = _safe_relative(raw["issue"], path, label + ".issue")
        if issue in issues:
            raise PipelineError("AEP-PIPE-SCHEMA", path, "duplicate owning issue {!r}".format(issue), 2)
        issues.add(issue)
        dependencies = _require_string_list(raw["depends_on"], path, label + ".depends_on")
        _require_string_list(raw["scope"], path, label + ".scope", allow_empty=False)
        allowed = _require_string_list(raw["allowed_paths"], path, label + ".allowed_paths", allow_empty=False)
        for allowed_path in allowed:
            _safe_relative(allowed_path, path, label + ".allowed_paths", allow_directory=True)
        if not any(issue == candidate or (candidate.endswith("/") and issue.startswith(candidate)) for candidate in allowed):
            raise PipelineError("AEP-PIPE-SCOPE", path, "owning issue is outside allowed_paths", 2)
        checks = raw["acceptance_checks"]
        if not isinstance(checks, list) or not checks:
            raise PipelineError("AEP-PIPE-SCHEMA", path, "{} acceptance_checks must be nonempty".format(label), 2)
        check_ids: set = set()
        for check_index, check_value in enumerate(checks):
            check = _require_keys(check_value, CHECK_KEYS, path, "{}.acceptance_checks[{}]".format(label, check_index))
            check_id = _require_string(check["id"], path, label + ".acceptance_checks.id")
            if check_id in check_ids:
                raise PipelineError("AEP-PIPE-SCHEMA", path, "duplicate acceptance check id {!r}".format(check_id), 2)
            check_ids.add(check_id)
            _require_string_list(check["argv"], path, label + ".acceptance_checks.argv", allow_empty=False)
            timeout = check["timeout_seconds"]
            if not isinstance(timeout, int) or isinstance(timeout, bool) or not 1 <= timeout <= 3600:
                raise PipelineError("AEP-PIPE-SCHEMA", path, "acceptance timeout must be an integer from 1 through 3600", 2)
        if raw["review"] != "INDEPENDENT":
            raise PipelineError("AEP-PIPE-AUTH", path, "pipeline milestones require review INDEPENDENT")
        milestones.append(Milestone(raw=raw, digest=_canonical_digest(raw)))

    by_id = {item.milestone_id: item for item in milestones}
    for milestone in milestones:
        for dependency in milestone.raw["depends_on"]:
            if dependency not in by_id:
                raise PipelineError("AEP-PIPE-SCHEMA", path, "unknown dependency {!r}".format(dependency), 2)
            if by_id[dependency].raw["order"] >= milestone.raw["order"]:
                raise PipelineError("AEP-PIPE-SCHEMA", path, "dependency {!r} must have a lower order".format(dependency), 2)
    ordered = sorted(milestones, key=lambda item: (item.raw["order"], item.milestone_id))
    return ordered


def _parse_state(text: str, milestone: Milestone) -> Dict[str, Any]:
    path = milestone.issue
    state = dict(_require_keys(_extract_json_block(text, STATE_BEGIN, STATE_END, path), STATE_KEYS, path, "pipeline state"))
    if state["schema"] != STATE_SCHEMA:
        raise PipelineError("AEP-PIPE-SCHEMA", path, "unsupported state schema {!r}".format(state["schema"]), 2)
    if state["milestone_id"] != milestone.milestone_id:
        raise PipelineError("AEP-PIPE-AUTH", path, "state milestone_id does not match its contract")
    if state["authority_digest"] != milestone.digest:
        raise PipelineError("AEP-PIPE-AUTH", path, "state authority_digest does not match accepted contract")
    if state["state"] not in STATES:
        raise PipelineError("AEP-PIPE-SCHEMA", path, "unsupported milestone state {!r}".format(state["state"]), 2)
    if not isinstance(state["attempt"], int) or isinstance(state["attempt"], bool) or state["attempt"] < 0:
        raise PipelineError("AEP-PIPE-SCHEMA", path, "attempt must be a nonnegative integer", 2)
    for nullable in ("implementor", "base_revision", "target_revision"):
        if state[nullable] is not None:
            _require_string(state[nullable], path, nullable)
    for revision_field in ("base_revision", "target_revision"):
        value = state[revision_field]
        if value is not None and FULL_REVISION_RE.fullmatch(value) is None:
            raise PipelineError("AEP-PIPE-SCHEMA", path, "{} must be a full lowercase Git revision".format(revision_field), 2)
    _require_string_list(state["verification_evidence"], path, "verification_evidence")
    _require_string_list(state["review_references"], path, "review_references")
    events = state["events"]
    if not isinstance(events, list) or not events:
        raise PipelineError("AEP-PIPE-SCHEMA", path, "events must be a nonempty array", 2)
    previous: Optional[str] = None
    for index, event_value in enumerate(events):
        event = _require_keys(event_value, EVENT_KEYS, path, "events[{}]".format(index))
        if event["sequence"] != index + 1:
            raise PipelineError("AEP-PIPE-SCHEMA", path, "event sequence must be contiguous from 1", 2)
        _require_string(event["actor"], path, "event actor")
        _require_string(event["reason"], path, "event reason")
        if not isinstance(event["utc"], str) or UTC_RE.fullmatch(event["utc"]) is None:
            raise PipelineError("AEP-PIPE-SCHEMA", path, "event utc must be second-precision UTC", 2)
        if index == 0:
            if event["from"] is not None or event["to"] != "AUTHORIZED":
                raise PipelineError("AEP-PIPE-SCHEMA", path, "first event must be null to AUTHORIZED", 2)
        else:
            if event["from"] != previous or not _legal_transition(previous, event["to"]):
                raise PipelineError("AEP-PIPE-SCHEMA", path, "event {} records an illegal transition".format(index + 1), 2)
        previous = event["to"]
    if previous != state["state"]:
        raise PipelineError("AEP-PIPE-SCHEMA", path, "final event does not match current state", 2)
    if state["state"] in {"IN_PROGRESS", "AWAITING_PEER_REVIEW", "CHANGES_REQUIRED", "ACCEPTED"}:
        if state["implementor"] is None or state["base_revision"] is None or state["attempt"] < 1:
            raise PipelineError("AEP-PIPE-SCHEMA", path, "active state lacks implementor/base/attempt", 2)
    if state["state"] in {"AWAITING_PEER_REVIEW", "CHANGES_REQUIRED", "ACCEPTED"} and state["target_revision"] is None:
        raise PipelineError("AEP-PIPE-SCHEMA", path, "review state lacks target_revision", 2)
    return state


def _validate_state_references(root: Path, milestone: Milestone, state: Mapping[str, Any]) -> None:
    evidence_records: List[Mapping[str, Any]] = []
    for reference in state["verification_evidence"]:
        _safe_relative(reference, milestone.issue, "verification evidence reference")
        if not reference.startswith("EVIDENCE/") or not reference.endswith(".json"):
            raise PipelineError("AEP-PIPE-STATE", milestone.issue, "verification evidence must reference EVIDENCE/*.json")
        path = root / PurePosixPath(reference)
        try:
            resolved = path.resolve(strict=True)
            resolved.relative_to(root.resolve())
        except (OSError, ValueError) as error:
            raise PipelineError("AEP-PIPE-STATE", milestone.issue, "verification evidence does not resolve safely: {}".format(error))
        if path.is_symlink() or not resolved.is_file():
            raise PipelineError("AEP-PIPE-STATE", milestone.issue, "verification evidence is not a regular non-symlink file")
        record = _json_load(_read_text(resolved, reference), reference)
        if not isinstance(record, dict):
            raise PipelineError("AEP-PIPE-STATE", reference, "verification evidence must be a JSON object")
        expected = {
            "schema": EVIDENCE_SCHEMA,
            "milestone_id": milestone.milestone_id,
            "authority_digest": milestone.digest,
            "result": "PASS",
        }
        for key, value in expected.items():
            if record.get(key) != value:
                raise PipelineError("AEP-PIPE-STATE", reference, "evidence field {!r} does not match state authority".format(key))
        if FULL_REVISION_RE.fullmatch(str(record.get("target_revision", ""))) is None:
            raise PipelineError("AEP-PIPE-STATE", reference, "evidence target_revision is invalid")
        evidence_records.append(record)

    for reference in state["review_references"]:
        prefix = milestone.issue + "#"
        if not reference.startswith(prefix) or not reference[len(prefix):]:
            raise PipelineError("AEP-PIPE-STATE", milestone.issue, "review reference must identify a section in the owning issue")

    if state["state"] in {"AWAITING_PEER_REVIEW", "CHANGES_REQUIRED", "ACCEPTED"}:
        if not evidence_records or evidence_records[-1]["target_revision"] != state["target_revision"]:
            raise PipelineError("AEP-PIPE-STATE", milestone.issue, "review state lacks matching successful verification evidence")
    if state["state"] == "ACCEPTED" and not state["review_references"]:
        raise PipelineError("AEP-PIPE-STATE", milestone.issue, "accepted state lacks a durable review reference")


def _legal_transition(source: str, target: str) -> bool:
    if target == "BLOCKED_HUMAN_AUTHORITY":
        return source not in {"ACCEPTED", "BLOCKED_HUMAN_AUTHORITY"}
    return (source, target) in TRANSITIONS


def _resolve_owned_path(root: Path, relative: str) -> Path:
    _safe_relative(relative, "PROJECT_SPEC.md", "issue")
    root_resolved = root.resolve()
    candidate = root / PurePosixPath(relative)
    try:
        resolved = candidate.resolve(strict=True)
    except OSError as error:
        raise PipelineError("AEP-PIPE-IO", relative, "cannot resolve owning issue: {}".format(error), 2)
    try:
        resolved.relative_to(root_resolved)
    except ValueError:
        raise PipelineError("AEP-PIPE-SCOPE", relative, "owning issue escapes repository", 2)
    if candidate.is_symlink() or not resolved.is_file():
        raise PipelineError("AEP-PIPE-SCOPE", relative, "owning issue must be a regular non-symlink file", 2)
    return resolved


def _evidence_directory(root: Path) -> Path:
    root_resolved = root.resolve()
    candidate = root_resolved / "EVIDENCE"
    try:
        metadata = candidate.lstat()
    except OSError as error:
        raise PipelineError("AEP-PIPE-IO", "EVIDENCE", "evidence directory is unavailable: {}".format(error), 2)
    if stat.S_ISLNK(metadata.st_mode):
        raise PipelineError("AEP-PIPE-SCOPE", "EVIDENCE", "evidence directory must not be a symlink", 2)
    if not stat.S_ISDIR(metadata.st_mode):
        raise PipelineError("AEP-PIPE-IO", "EVIDENCE", "evidence path must be a directory", 2)
    try:
        resolved = candidate.resolve(strict=True)
        resolved.relative_to(root_resolved)
    except (OSError, ValueError) as error:
        raise PipelineError("AEP-PIPE-SCOPE", "EVIDENCE", "evidence directory escapes repository: {}".format(error), 2)
    if resolved != candidate:
        raise PipelineError("AEP-PIPE-SCOPE", "EVIDENCE", "evidence directory does not resolve to its owned path", 2)
    return resolved


def _structural_gate(root: Path) -> None:
    findings = validate_repository(root)
    if not findings:
        return
    first = findings[0]
    operational = any(item.kind in {"ERROR", "UNSUPPORTED"} for item in findings)
    raise PipelineError(
        "AEP-PIPE-STRUCTURE", first.path,
        "structural validator returned {} finding(s); first: {}".format(len(findings), first.render()),
        2 if operational else 1,
    )


def _load_context(root: Path) -> Context:
    if not root.exists() or not root.is_dir():
        raise PipelineError("AEP-PIPE-IO", str(root), "repository root is not a directory", 2)
    root = root.resolve()
    _structural_gate(root)
    _evidence_directory(root)
    specification_bytes = _read_bytes(root / "PROJECT_SPEC.md", "PROJECT_SPEC.md")
    try:
        spec_text = specification_bytes.decode("utf-8")
    except UnicodeError as error:
        raise PipelineError("AEP-PIPE-IO", "PROJECT_SPEC.md", "cannot decode UTF-8 text: {}".format(error), 2)
    milestones = _parse_contract_text(spec_text, "PROJECT_SPEC.md")
    states: Dict[str, Dict[str, Any]] = {}
    issue_texts: Dict[str, str] = {}
    issue_bytes: Dict[str, bytes] = {}
    for milestone in milestones:
        issue_path = _resolve_owned_path(root, milestone.issue)
        raw_issue = _read_bytes(issue_path, milestone.issue)
        try:
            issue_text = raw_issue.decode("utf-8")
        except UnicodeError as error:
            raise PipelineError("AEP-PIPE-IO", milestone.issue, "cannot decode UTF-8 text: {}".format(error), 2)
        metadata = _metadata(issue_text, milestone.issue)
        expected_id = PurePosixPath(milestone.issue).stem
        if metadata.get("ID") != expected_id:
            raise PipelineError("AEP-PIPE-SCHEMA", milestone.issue, "issue ID must match its filename", 2)
        if metadata.get("Milestone") != milestone.milestone_id:
            raise PipelineError("AEP-PIPE-STATE", milestone.issue, "issue Milestone metadata does not match the contract")
        if metadata.get("Review") != milestone.raw["review"]:
            raise PipelineError("AEP-PIPE-STATE", milestone.issue, "issue Review metadata does not match the contract")
        state = _parse_state(issue_text, milestone)
        _validate_state_references(root, milestone, state)
        _validate_revision_references(root, milestone, state)
        expected_status = ISSUE_STATUS[state["state"]]
        if metadata.get("Status") != expected_status:
            raise PipelineError(
                "AEP-PIPE-STATE", milestone.issue,
                "issue status {!r} does not match state {} (expected {})".format(metadata.get("Status"), state["state"], expected_status),
            )
        states[milestone.milestone_id] = state
        issue_texts[milestone.milestone_id] = issue_text
        issue_bytes[milestone.milestone_id] = raw_issue
    return Context(
        root=root,
        milestones=milestones,
        states=states,
        issue_texts=issue_texts,
        specification_bytes=specification_bytes,
        issue_bytes=issue_bytes,
    )


def _dependencies_satisfied(context: Context, milestone: Milestone) -> bool:
    return all(context.states[dependency]["state"] == "ACCEPTED" for dependency in milestone.raw["depends_on"])


def _selected(context: Context) -> Optional[str]:
    for milestone in context.milestones:
        state = context.states[milestone.milestone_id]["state"]
        if state != "ACCEPTED" and _dependencies_satisfied(context, milestone):
            return milestone.milestone_id
    return None


def _status_payload(context: Context) -> Dict[str, Any]:
    selected = _selected(context)
    return {
        "schema": STATUS_SCHEMA,
        "specification_status": "ACCEPTED",
        "structural_validation": "PASS",
        "selected_milestone": selected,
        "milestones": [
            {
                "id": milestone.milestone_id,
                "order": milestone.raw["order"],
                "issue": milestone.issue,
                "authority_digest": milestone.digest,
                "state": context.states[milestone.milestone_id]["state"],
                "dependencies_satisfied": _dependencies_satisfied(context, milestone),
                "selected": milestone.milestone_id == selected,
            }
            for milestone in context.milestones
        ],
    }


def _git(root: Path, arguments: Sequence[str], check: bool = True) -> subprocess.CompletedProcess:
    try:
        result = subprocess.run(
            ["git"] + list(arguments), cwd=str(root), stdout=subprocess.PIPE,
            stderr=subprocess.PIPE, text=True, check=False, timeout=30,
        )
    except (OSError, subprocess.TimeoutExpired) as error:
        raise PipelineError("AEP-PIPE-GIT", ".git", "cannot execute local Git query: {}".format(error), 2)
    if check and result.returncode != 0:
        message = (result.stderr or result.stdout).strip() or "Git command failed"
        raise PipelineError("AEP-PIPE-GIT", ".git", message, 2)
    return result


def _head(root: Path) -> str:
    value = _git(root, ["rev-parse", "HEAD"]).stdout.strip()
    if FULL_REVISION_RE.fullmatch(value) is None:
        raise PipelineError("AEP-PIPE-GIT", ".git", "HEAD did not resolve to a full revision", 2)
    return value


def _validate_revision_references(root: Path, milestone: Milestone, state: Mapping[str, Any]) -> None:
    for field in ("base_revision", "target_revision"):
        revision = state[field]
        if revision is None:
            continue
        result = _git(root, ["cat-file", "-e", revision + "^{commit}"], check=False)
        if result.returncode != 0:
            raise PipelineError("AEP-PIPE-STATE", milestone.issue, "{} does not resolve to a local commit".format(field))


def _worktree_paths(root: Path, include_ignored: bool = False) -> Tuple[List[str], List[str]]:
    output = _git(
        root,
        ["status", "--porcelain=v1", "-z", "--untracked-files=all", "--no-renames"],
    ).stdout
    changed = sorted(entry[3:] for entry in output.split("\0") if len(entry) >= 4)
    ignored: List[str] = []
    if include_ignored:
        ignored_output = _git(
            root,
            ["ls-files", "--others", "--ignored", "--exclude-standard", "-z"],
        ).stdout
        ignored = sorted(entry for entry in ignored_output.split("\0") if entry)
    return changed, ignored


def _require_clean(root: Path, include_ignored: bool = False) -> None:
    changed, ignored = _worktree_paths(root, include_ignored=include_ignored)
    if changed:
        raise PipelineError("AEP-PIPE-GIT", ".git", "working tree is not clean: {}".format(", ".join(changed[:8])))
    if ignored:
        raise PipelineError(
            "AEP-PIPE-GIT", ".git",
            "review submission contains ignored paths: {}".format(", ".join(ignored[:8])),
        )


def _target_revision(root: Path, supplied: str) -> str:
    if not isinstance(supplied, str) or FULL_REVISION_RE.fullmatch(supplied) is None:
        raise PipelineError("AEP-PIPE-TARGET", ".git", "target must be a full lowercase 40-character commit")
    resolved = _git(root, ["rev-parse", "--verify", supplied + "^{commit}"]).stdout.strip()
    if resolved != supplied:
        raise PipelineError("AEP-PIPE-TARGET", ".git", "target does not resolve to the supplied commit")
    return resolved


def _path_allowed(path: str, allowed: Sequence[str]) -> bool:
    return any(path == candidate or (candidate.endswith("/") and path.startswith(candidate)) for candidate in allowed)


def _parse_intervening_registry(text: str, path: str) -> List[Mapping[str, Any]]:
    """Parse the intervening-authority registry from a milestone issue.

    Fail closed: absent markers mean no registry; present markers must wrap
    exactly one well-formed ``aep-intervening-authority/v2`` object. A present
    but null or malformed block is never treated as an absent registry.
    """
    if text.count(INTERVENING_BEGIN) == 0 and text.count(INTERVENING_END) == 0:
        return []
    block = _extract_json_block(text, INTERVENING_BEGIN, INTERVENING_END, path)
    if not isinstance(block, dict):
        raise PipelineError("AEP-PIPE-SCHEMA", path, "intervening-authority registry must be a JSON object", 2)
    block = _require_keys(block, INTERVENING_KEYS, path, "intervening-authority registry")
    if block["schema"] != INTERVENING_SCHEMA:
        raise PipelineError("AEP-PIPE-SCHEMA", path, "unsupported intervening-authority schema {!r}".format(block["schema"]), 2)
    entries = block["entries"]
    if not isinstance(entries, list):
        raise PipelineError("AEP-PIPE-SCHEMA", path, "intervening-authority entries must be an array", 2)
    for entry in entries:
        extra = {"assessment"} if isinstance(entry, dict) and "assessment" in entry else set()
        _require_keys(entry, INTERVENING_ENTRY_KEYS | extra, path, "intervening-authority entry")
        if extra and entry["assessment"] != "accepted-requirement/v1":
            raise PipelineError("AEP-PIPE-SCHEMA", path, "unsupported intervening assessment", 2)
        _require_string(entry["issue"], path, "intervening-authority issue")
        for field in ("from", "to"):
            if FULL_REVISION_RE.fullmatch(_require_string(entry[field], path, field)) is None:
                raise PipelineError("AEP-PIPE-SCHEMA", path, "intervening-authority {} must be a full lowercase Git revision".format(field), 2)
        declared = entry["paths"]
        if not isinstance(declared, list):
            raise PipelineError("AEP-PIPE-SCHEMA", path, "intervening-authority paths must be an array", 2)
        normalized: List[str] = []
        for spec in declared:
            spec = _safe_relative(spec, path, "intervening-authority path", allow_directory=True)
            if spec in normalized:
                raise PipelineError("AEP-PIPE-SCHEMA", path, "intervening-authority paths contain duplicate {!r}".format(spec), 2)
            normalized.append(spec)
        _require_real_utc(entry["recorded_utc"], path, "intervening-authority recorded_utc")
        if ACTOR_RE.fullmatch(_require_string(entry["recorded_by"], path, "recorded_by")) is None:
            raise PipelineError("AEP-PIPE-SCHEMA", path, "intervening-authority recorded_by must be a bounded participant label", 2)
    return entries


def _fence_line_states(text: str) -> List[Tuple[int, str, bool]]:
    """Classify each line as fenced content/delimiter with CommonMark fence rules.

    A closing fence must use the same marker character, run at least as long
    as the opening run, and carry no info string; a shorter or info-bearing
    line stays inside the block, so a fenced example cannot expose its
    contents as live records. Yields ``(offset, line, fenced)`` triples.
    """
    states: List[Tuple[int, str, bool]] = []
    fence_char: Optional[str] = None
    fence_len = 0
    offset = 0
    for line in text.splitlines(keepends=True):
        match = FENCE_RE.match(line)
        if fence_char is None:
            if match is not None:
                fence_char = match.group(1)[0]
                fence_len = len(match.group(1))
                states.append((offset, line, True))
            else:
                states.append((offset, line, False))
        else:
            states.append((offset, line, True))
            if (
                match is not None and match.group(1)[0] == fence_char
                and len(match.group(1)) >= fence_len and not line[match.end():].strip()
            ):
                fence_char = None
        offset += len(line)
    return states


def _strip_fenced_blocks(text: str) -> str:
    """Remove fenced code blocks so examples/templates cannot spoof records."""
    return "".join(line for _offset, line, fenced in _fence_line_states(text) if not fenced)


def _structured_block_region(text: str, begin: str, end: str) -> Tuple[List[int], List[int]]:
    """Offsets of block markers appearing outside fenced code blocks."""
    begins: List[int] = []
    ends: List[int] = []
    for offset, line, fenced in _fence_line_states(text):
        if fenced:
            continue
        index = line.find(begin)
        while index >= 0:
            begins.append(offset + index)
            index = line.find(begin, index + 1)
        index = line.find(end)
        while index >= 0:
            ends.append(offset + index)
            index = line.find(end, index + 1)
    return begins, ends


def _extract_structured_block(text: str, begin: str, end: str, path: str, label: str) -> Any:
    """Extract the single fence-depth-0 marker-delimited JSON block of one kind."""
    begins, ends = _structured_block_region(text, begin, end)
    if len(begins) != 1 or len(ends) != 1:
        raise PipelineError(
            "AEP-PIPE-SCHEMA", path,
            "expected exactly one {} block; found begin={} end={}".format(label, len(begins), len(ends)),
            2,
        )
    start = begins[0] + len(begin)
    finish = ends[0]
    if finish <= start:
        raise PipelineError("AEP-PIPE-SCHEMA", path, "{} marker order is invalid".format(label), 2)
    body = text[start:finish]
    match = re.fullmatch(r"\s*```json\n(?P<json>.*)\n```\s*", body, re.DOTALL)
    if match is None:
        raise PipelineError("AEP-PIPE-SCHEMA", path, "{} content must be one fenced json block".format(label), 2)
    return _json_load(match.group("json"), path)


def _review_field(body: str, path: str, *names: str) -> str:
    found: List[str] = []
    for name in names:
        pattern = re.compile(r"^- \*\*" + re.escape(name) + r":\*\*\s*(?P<value>.+?)\s*$", re.MULTILINE)
        found.extend(match.group("value") for match in pattern.finditer(body))
    if len(found) != 1:
        raise PipelineError("AEP-PIPE-REVIEW", path, "latest review must contain exactly one of {}".format(names), 2)
    value = found[0].strip().strip("`").strip()
    if value.startswith("**") and value.endswith("**."):
        value = value[2:-3].strip()
    return value.rstrip(".").strip().strip("`").strip()


def _parse_review_fields(body: str, path: str) -> Tuple[str, int, str]:
    """The reviewed target, finding count, and disposition of one round body."""
    target = _review_field(body, path, "Reviewed target", "Reviewed immutable state")
    target_matches = BOUNDED_REVISION_FIND_RE.findall(target)
    if len(target_matches) != 1:
        raise PipelineError(
            "AEP-PIPE-REVIEW", path,
            "reviewed target must contain exactly one boundary-delimited full lowercase Git revision",
            2,
        )
    material_text = _review_field(body, path, "Open material findings")
    if COUNT_FULL_RE.fullmatch(material_text) is None:
        raise PipelineError(
            "AEP-PIPE-REVIEW", path,
            "open material findings must be exactly one bare nonnegative integer",
            2,
        )
    disposition = _review_field(body, path, "Disposition")
    if disposition not in DISPOSITIONS:
        raise PipelineError("AEP-PIPE-REVIEW", path, "unsupported disposition {!r}".format(disposition), 2)
    return target_matches[0], int(material_text), disposition


def _latest_review(text: str, path: str) -> Tuple[ReviewRound, str]:
    stripped = _strip_fenced_blocks(text)
    sections = list(REVIEW_SECTION_RE.finditer(stripped))
    if len(sections) != 1:
        raise PipelineError(
            "AEP-PIPE-REVIEW", path,
            "exactly one unfenced Independent review rounds section is required (found {})".format(len(sections)),
            2,
        )
    section_start = sections[0].start()
    section_end = stripped.find("\n## ", sections[0].end())
    section = stripped[section_start:] if section_end < 0 else stripped[section_start:section_end]
    for line in section.splitlines():
        if line.startswith("### ") and REVIEW_HEADING_RE.match(line) is None:
            raise PipelineError(
                "AEP-PIPE-REVIEW", path,
                "review section contains a malformed round heading: {!r}".format(line.strip()),
                2,
            )
    headings = list(REVIEW_HEADING_RE.finditer(section))
    if not headings:
        raise PipelineError("AEP-PIPE-REVIEW", path, "no durable independent review round is recorded", 2)
    heading = headings[-1]
    if any(other.group("utc") >= heading.group("utc") for other in headings[:-1]):
        raise PipelineError(
            "AEP-PIPE-REVIEW", path,
            "latest review round is not strictly later than every prior round; applicable round is ambiguous",
            2,
        )
    body = section[heading.end():]
    target, material, disposition = _parse_review_fields(body, path)
    return (
        ReviewRound(
            utc=heading.group("utc"), reviewer=heading.group("reviewer").strip(),
            target=target, material_findings=material, disposition=disposition,
        ),
        body,
    )


def _tolerant_latest_review(text: str, path: str) -> ReviewRound:
    """Latest review round of a non-milestone issue, accepting prose field styles.

    Milestone review parsing (``_parse_latest_review``) requires the strict
    machine format; independently reviewed contract amendments recorded their
    rounds in prose (``**APPROVED**.`` / ``Reviewed immutable state``). This
    parser accepts both but enforces the same substance: exactly one unfenced
    review-rounds section; a uniquely latest round; exactly one
    boundary-delimited full revision; a finding count that is exactly one bare
    nonnegative integer; and a known disposition. Unknown, negated,
    conflicting, malformed, or example-only records refuse rather than guess.
    """
    return _latest_review(text, path)[0]


@lru_cache(maxsize=512)
def _commit_paths(root: Path, commit: str) -> List[str]:
    """Paths touched by a commit against every parent (merge-aware).

    Plain ``diff-tree`` reports nothing for merge commits, hiding substantive
    merge content; ``-m`` diffs against each parent and the union is the
    complete touch set.
    """
    output = _git(root, ["diff-tree", "--root", "-m", "--no-renames", "--no-commit-id", "--name-only", "-r", "-z", commit]).stdout
    return sorted(set(output.split("\0")[:-1]))


def _is_ancestor(root: Path, ancestor: str, descendant: str) -> bool:
    return _git(root, ["merge-base", "--is-ancestor", ancestor, descendant], check=False).returncode == 0


def _issue_introduction(root: Path, issue: str, registry_path: str) -> str:
    """Oldest commit adding the authority-record file: the durable moment the separate authority began."""
    added = _git(root, ["log", "--diff-filter=A", "--format=%H", "--reverse", "--", issue]).stdout.splitlines()
    if not added:
        raise PipelineError("AEP-PIPE-SCOPE", registry_path, "authority record {} has no introduction commit".format(issue))
    return added[0]


def _require_scope_files(value: Any, path: str, label: str) -> List[str]:
    items = _require_string_list(value, path, label)
    for item in items:
        _safe_relative(item, path, label + " item")
        if item.endswith("/"):
            raise PipelineError("AEP-PIPE-SCHEMA", path, "{} must name exact files, not directories".format(label), 2)
    return items


def _optional_revision(value: Any, path: str, label: str) -> Optional[str]:
    if value is None:
        return None
    if not isinstance(value, str) or FULL_REVISION_RE.fullmatch(value) is None:
        raise PipelineError("AEP-PIPE-SCHEMA", path, "{} must be null or a full lowercase Git revision".format(label), 2)
    return value


def _require_real_utc(value: Any, path: str, label: str) -> None:
    if not isinstance(value, str) or UTC_RE.fullmatch(value) is None:
        raise PipelineError("AEP-PIPE-SCHEMA", path, "{} must be a UTC timestamp".format(label), 2)
    try:
        dt.datetime.strptime(value, "%Y-%m-%dT%H:%M:%SZ")
    except ValueError:
        raise PipelineError("AEP-PIPE-SCHEMA", path, "{} must be a valid UTC datetime".format(label), 2)


def _parse_authority_decision(text: str, path: str) -> Mapping[str, Any]:
    """The single machine-readable owner-decision record of an authority issue.

    This block — not the prose narrative — carries the machine-critical
    decision facts. Absence refuses at the authority layer; malformed,
    duplicated, or fenced-example blocks refuse at the schema layer.
    """
    begins, ends = _structured_block_region(text, DECISION_BLOCK_BEGIN, DECISION_BLOCK_END)
    if not begins and not ends:
        raise PipelineError(
            "AEP-PIPE-SCOPE", path,
            "no durable machine-readable owner decision is recorded",
        )
    block = _require_keys(
        _extract_structured_block(text, DECISION_BLOCK_BEGIN, DECISION_BLOCK_END, path, "authority-decision"),
        DECISION_BLOCK_KEYS, path, "authority-decision block",
    )
    if block["schema"] != DECISION_BLOCK_SCHEMA:
        raise PipelineError("AEP-PIPE-SCHEMA", path, "unsupported authority-decision schema {!r}".format(block["schema"]), 2)
    if not isinstance(block["decision_id"], str) or BLOCK_ID_RE.fullmatch(block["decision_id"]) is None:
        raise PipelineError("AEP-PIPE-SCHEMA", path, "authority-decision decision_id must be a bounded identifier", 2)
    if block["authority"] != "HUMAN":
        raise PipelineError("AEP-PIPE-SCHEMA", path, "authority-decision authority must be HUMAN", 2)
    if _require_string(block["state"], path, "decision state") not in DECISION_STATES:
        raise PipelineError(
            "AEP-PIPE-SCHEMA", path,
            "authority-decision state must be one of {}".format(", ".join(sorted(DECISION_STATES))),
            2,
        )
    if block["unblock"] != "SATISFIED":
        raise PipelineError("AEP-PIPE-SCHEMA", path, "authority-decision unblock must be the literal SATISFIED", 2)
    _require_real_utc(block["decided_utc"], path, "authority-decision decided_utc")
    if (
        not isinstance(block["decided_by"], str)
        or ACTOR_RE.fullmatch(block["decided_by"]) is None
        or not block["decided_by"].startswith("human:")
    ):
        raise PipelineError("AEP-PIPE-SCHEMA", path, "authority-decision decided_by must be a human: participant label", 2)
    _require_scope_files(block["scope"], path, "authority-decision scope")
    _optional_revision(block["recorded_commit"], path, "authority-decision recorded_commit")
    return block


def _parse_review_round_block(text: str, path: str) -> Mapping[str, Any]:
    """The single machine-readable independent-review record of an authority issue."""
    begins, ends = _structured_block_region(text, REVIEW_BLOCK_BEGIN, REVIEW_BLOCK_END)
    if not begins and not ends:
        raise PipelineError(
            "AEP-PIPE-REVIEW", path,
            "no durable machine-readable independent review round is recorded",
            2,
        )
    block = _require_keys(
        _extract_structured_block(text, REVIEW_BLOCK_BEGIN, REVIEW_BLOCK_END, path, "review-round"),
        REVIEW_BLOCK_KEYS, path, "review-round block",
    )
    if block["schema"] != REVIEW_BLOCK_SCHEMA:
        raise PipelineError("AEP-PIPE-SCHEMA", path, "unsupported review-round schema {!r}".format(block["schema"]), 2)
    if not isinstance(block["round_id"], str) or BLOCK_ID_RE.fullmatch(block["round_id"]) is None:
        raise PipelineError("AEP-PIPE-SCHEMA", path, "review-round round_id must be a bounded identifier", 2)
    if not isinstance(block["reviewer"], str) or ACTOR_RE.fullmatch(block["reviewer"]) is None:
        raise PipelineError("AEP-PIPE-SCHEMA", path, "review-round reviewer must be a bounded participant label", 2)
    _require_real_utc(block["round_utc"], path, "review-round round_utc")
    if not isinstance(block["target"], str) or FULL_REVISION_RE.fullmatch(block["target"]) is None:
        raise PipelineError("AEP-PIPE-SCHEMA", path, "review-round target must be a full lowercase Git revision", 2)
    if _require_string(block["disposition"], path, "review disposition") not in DISPOSITIONS:
        raise PipelineError("AEP-PIPE-SCHEMA", path, "review-round disposition must be one of {}".format(", ".join(sorted(DISPOSITIONS))), 2)
    findings = block["open_material_findings"]
    if isinstance(findings, bool) or not isinstance(findings, int) or findings < 0:
        raise PipelineError("AEP-PIPE-SCHEMA", path, "review-round open_material_findings must be a nonnegative integer", 2)
    _require_scope_files(block["scope"], path, "review-round scope")
    _optional_revision(block["recorded_commit"], path, "review-round recorded_commit")
    return block


def _decision_identity(block: Mapping[str, Any]) -> Tuple[Any, ...]:
    return (
        block["decision_id"], block["authority"], block["state"], tuple(block["scope"]),
        block["unblock"], block["decided_utc"], block["decided_by"],
    )


def _review_identity(block: Mapping[str, Any]) -> Tuple[Any, ...]:
    return (
        block["round_id"], block["round_utc"], block["reviewer"], block["target"],
        block["disposition"], block["open_material_findings"], tuple(block["scope"]),
    )


def _block_anchor(root: Path, issue: str, identifier: str, recorded: Optional[str], label: str) -> str:
    """Commit durably recording a machine block: explicit, else first pickaxe hit."""
    if recorded is not None:
        result = _git(root, ["cat-file", "-e", recorded + "^{commit}"], check=False)
        if result.returncode != 0:
            raise PipelineError("AEP-PIPE-SCOPE", issue, "{} recorded_commit does not resolve to a local commit".format(label))
        return recorded
    hits = _git(root, ["log", "--reverse", "--format=%H", "-S" + identifier, "--", issue]).stdout.splitlines()
    if not hits:
        raise PipelineError("AEP-PIPE-SCOPE", issue, "no durable commit records the {} identifier".format(label))
    return hits[0]


def _decision_prose_body(stripped: str, heading: "re.Match[str]") -> str:
    rest = stripped[heading.end():]
    following = ANY_HEADING_RE.search(rest)
    return rest[: following.start()] if following is not None else rest


def _decision_attributed(body: str, decided_by: str, metadata: Mapping[str, str]) -> bool:
    if DECISION_ATTRIBUTION_RE.search(body) is None:
        return False
    return decided_by in body or metadata.get("Owner") == decided_by


def _verify_decision_effect(body: str, issue: str, label: str) -> None:
    """A decision narrative must record an effective positive decision.

    Applies to the current record and to the historical content at a migration
    anchor alike: a pending, negated, declined, or denied decision can never
    substantiate an EFFECTIVE machine record, regardless of review class.
    Decision-level markers refuse anywhere in the body; exclusions of
    particular paths are judged against the claimed scope per clause by
    _verify_scope_consistent_prose, so a bounded authorization that excludes
    only non-claimed work remains effective.
    """
    if DECISION_POSITIVE_RE.search(body) is None:
        raise PipelineError("AEP-PIPE-SCOPE", issue, "{} contains no positive decision verb".format(label))
    if (
        DECISION_EFFECT_BLOCK_RE.search(body) is not None
        or DECISION_CONTRACTION_RE.search(body) is not None
        or DECISION_DECLINE_RE.search(body) is not None
    ):
        raise PipelineError(
            "AEP-PIPE-SCOPE", issue,
            "{} is negated, pending, declined, or otherwise not effective".format(label),
        )


def _verify_scope_consistent_prose(body: str, scope: Sequence[str], issue: str, label: str) -> None:
    """The narrative must not expressly contradict the claimed machine scope.

    The structured block is the machine source of the authorized or reviewed
    scope; this cross-check refuses when the accompanying narrative — current
    prose or the historical content at a migration anchor — names a claimed
    path in a clause that expressly excludes it (for example "AGENTS.md is
    expressly NOT authorized"), so a later projection cannot widen the scope
    beyond what the durable record actually granted. Exclusion clauses that
    name only non-claimed work (a bounded decision's ordinary boundary) do
    not contradict the block.
    """
    if not scope:
        return
    claimed = sorted(set(scope))
    for line in body.splitlines():
        for clause in CLAUSE_SPLIT_RE.split(line):
            excluded = [name for name in claimed if re.search(
                r"(?<![\w./-])" + re.escape(name) + r"(?![\w/-]|\.[\w.-])", clause
            )]
            if excluded and SCOPE_NEGATED_MENTION_RE.search(clause) is not None:
                raise PipelineError(
                    "AEP-PIPE-SCOPE", issue,
                    "{} expressly excludes claimed scope path(s): {}".format(label, ", ".join(excluded)),
                )


def _intervening_metadata(text: str, issue: str) -> Mapping[str, str]:
    stripped = _strip_fenced_blocks(text)
    headings = list(re.finditer(r"^## Metadata[ \t]*$", stripped, re.MULTILINE))
    if len(headings) != 1:
        raise PipelineError("AEP-PIPE-SCOPE", issue, "expected exactly one unfenced owning-issue Metadata section")
    return _metadata(stripped[headings[0].start():], issue)


def _verify_historical_record(
    text_at: str,
    issue: str,
    review_class: str,
    block: Mapping[str, Any],
    kind: str,
    qualified_conditions: Set[str],
) -> bool:
    """Check the facts together at one revision and report whether the block exists."""
    metadata_at = _intervening_metadata(text_at, issue)
    if metadata_at.get("Authority") != "HUMAN":
        raise PipelineError("AEP-PIPE-SCOPE", issue, "{} anchor does not record human authority".format(kind))
    if metadata_at.get("Review") != review_class:
        raise PipelineError("AEP-PIPE-SCOPE", issue, "historical review class differs from the registered record")
    if kind == "decision":
        begins, ends = _structured_block_region(text_at, DECISION_BLOCK_BEGIN, DECISION_BLOCK_END)
        if (begins or ends) and _decision_identity(_parse_authority_decision(text_at, issue)) != _decision_identity(block):
            raise PipelineError("AEP-PIPE-SCOPE", issue, "authority-decision fields changed since the anchor")
        _verify_decision_prose(text_at, issue, block, metadata_at)
        value = _unblock_value(text_at, issue)
        try:
            _verify_unblock_value(value, issue)
        except PipelineError:
            if begins or review_class != "INDEPENDENT" or not UNBLOCK_SATISFIED_RE.match(value):
                raise
            # A separate outstanding gate can appear in the same legacy
            # field. Require a reviewed interpretation of this exact text.
            qualified_conditions.add(value)
        return bool(begins)
    begins, ends = _structured_block_region(text_at, REVIEW_BLOCK_BEGIN, REVIEW_BLOCK_END)
    if (begins or ends) and _review_identity(_parse_review_round_block(text_at, issue)) != _review_identity(block):
        raise PipelineError("AEP-PIPE-SCOPE", issue, "review-round fields changed since the anchor")
    _verify_review_prose(text_at, issue, block, historical=True)
    return bool(begins)


def _canonical_self_record(text: str, issue: str, decision: Mapping[str, Any]) -> bool:
    """Recognize a closed record-only document; free text needs semantic review."""
    begins, ends = _structured_block_region(text, DECISION_BLOCK_BEGIN, DECISION_BLOCK_END)
    if begins:
        # The caller has already validated this block and its historical identity.
        text = text[:begins[0]] + text[ends[0] + len(DECISION_BLOCK_END):]
    owner = decision["decided_by"]
    condition = _unblock_value(text, issue)
    if condition not in {"SATISFIED", "SATISFIED - owner decision recorded in this issue"}:
        return False
    metadata = _intervening_metadata(text, issue)
    if metadata.get("Status") not in RESOLVED_ISSUE_STATUSES or metadata.get("ID") != Path(issue).stem:
        return False
    declaration = owner + " approved this separate authority record."
    permitted = {
        "# Intervening authority record", "# " + Path(issue).stem,
        "## Metadata", "## Investigation and decision", "## Independent review rounds", "## Blocker",
        "### Owner decision recorded " + decision["decided_utc"], declaration,
        "- **ID:** `" + Path(issue).stem + "`", "- **Status:** `" + metadata["Status"] + "`",
        "- **Authority:** `HUMAN`", "- **Review:** `SELF`", "- **Required:** `YES`", "- **Required:** `NO`",
        "- **Blocked from:** `NOT BLOCKED`", "- **Blocker:** `NONE`", "- **Unblock owner:** `" + owner + "`",
        "- **Unblock condition:** `" + condition + "`", "- **Unblock condition:** " + condition,
    }
    lines = [line for line in text.splitlines() if line.strip()]
    return declaration in lines and len(lines) == len(set(lines)) and set(lines) <= permitted


def _require_original_heading(root: Path, issue: str, anchor: str, heading: str) -> None:
    parents = _git(root, ["show", "-s", "--format=%P", anchor]).stdout.split()
    if parents and _git(root, ["log", "--full-history", "-m", "-1", "--format=%H",
                               "-S" + heading, *parents, "--", issue]).stdout.strip():
        raise PipelineError("AEP-PIPE-SCOPE", issue, "anchor skips an earlier version of this dated record")


def _verify_record_history(root: Path, issue: str, anchor: str, tip: str,
                           block: Mapping[str, Any], kind: str, review_class: str) -> Tuple[Set[str], bool]:
    """Check each distinct record and forbid erasing a native record on any edge."""
    heading = ("Owner decision recorded " + block["decided_utc"] if kind == "decision"
               else block["round_utc"] + " — " + block["reviewer"])
    _require_original_heading(root, issue, anchor, heading)
    # A canonical SELF can advance without an independent history assessment.
    # For an accepted round, earlier forks may still carry an unrelated prior
    # round. The independent assessor binds those versions at its source.
    options = [] if review_class == "SELF" else ["--ancestry-path"]
    revisions = _git(root, ["rev-list", "--reverse", "--topo-order", "--parents",
                            *options, anchor + ".." + tip]).stdout.splitlines()
    qualified_conditions: Set[str] = set()
    needs_self_assessment = False
    native = {}
    checked = {}
    versions = {}

    def version(revision: str) -> str:
        if revision not in versions:
            result = _git(root, ["rev-parse", "--verify", revision + ":" + issue], check=False)
            versions[revision] = result.stdout.strip() if result.returncode == 0 else ""
        return versions[revision]

    for line in [anchor] + revisions:
        revision, *parents = line.split()
        oid = version(revision)
        # Follow the approved lineage, plus every incoming edge that changes
        # the issue on a branch forked before approval. Unrelated commits on
        # that branch can inherit an older (or absent) record.
        incoming = revision != anchor and not any(parent in native for parent in parents)
        if incoming:
            if all(version(parent) == oid for parent in parents) and (parents or not oid):
                continue
        if not oid:
            raise PipelineError("AEP-PIPE-SCOPE", issue, "record absent during registered history")
        if oid not in checked:
            snapshot = _git(root, ["cat-file", "blob", oid]).stdout
            checked[oid] = _verify_historical_record(snapshot, issue, review_class, block, kind, qualified_conditions)
            if kind == "decision" and review_class == "SELF":
                needs_self_assessment |= not _canonical_self_record(snapshot, issue, block)
        native[revision] = checked[oid]
        if revision != anchor and not native[revision]:
            if any(native.get(parent) for parent in parents):
                raise PipelineError("AEP-PIPE-SCOPE", issue, "native record disappeared during registered history")

    return qualified_conditions, needs_self_assessment


def _verify_decision_prose(
    text: str,
    issue: str,
    decision: Mapping[str, Any],
    metadata: Mapping[str, str],
) -> None:
    """The human-readable owner decision must uniquely corroborate the block.

    The block is the machine source; this cross-check makes contradictory,
    duplicated, example-only, or forged narrative refuse instead of drifting
    from the machine record. For every review class the decision body must be
    free of negated, pending, declined, or contracted-negation language and
    must not expressly exclude the paths the block claims to authorize.
    """
    stripped = _strip_fenced_blocks(text)
    headings = list(DECISION_HEADING_ANY_RE.finditer(stripped))
    if len(headings) != 1:
        raise PipelineError(
            "AEP-PIPE-SCOPE", issue,
            "exactly one recorded owner decision is required (found {})".format(len(headings)),
        )
    heading = DECISION_HEADING_RE.match(stripped, headings[0].start())
    if heading is None or heading.group("utc") != decision["decided_utc"]:
        raise PipelineError(
            "AEP-PIPE-SCOPE", issue,
            "recorded owner decision does not match the durable decision block's decided_utc",
        )
    body = _decision_prose_body(stripped, heading)
    if not body.strip():
        raise PipelineError("AEP-PIPE-SCOPE", issue, "recorded owner decision has an empty body")
    if not _decision_attributed(body, decision["decided_by"], metadata):
        raise PipelineError(
            "AEP-PIPE-SCOPE", issue,
            "recorded owner decision is not attributed to the decision block's decider",
        )
    _verify_decision_effect(body, issue, "recorded owner decision")
    _verify_scope_consistent_prose(body, decision["scope"], issue, "recorded owner decision")


def _unblock_value(text: str, issue: str) -> str:
    """Exactly one unblock record, recording satisfaction without contradiction."""
    stripped = _strip_fenced_blocks(text)
    matches = list(UNBLOCK_FIELD_RE.finditer(stripped))
    if len(matches) != 1:
        raise PipelineError(
            "AEP-PIPE-SCOPE", issue,
            "exactly one Unblock condition record is required (found {})".format(len(matches)),
        )
    value = matches[0].group("value").strip()
    if len(value) > 1 and value.startswith("`") and value.endswith("`"):
        value = value[1:-1].strip()
    return value


def _verify_unblock_value(value: str, issue: str) -> None:
    if UNBLOCK_SATISFIED_RE.match(value) is None:
        raise PipelineError(
            "AEP-PIPE-SCOPE", issue,
            "intervening human-authority issue needs an Unblock condition recording satisfaction (it must begin with SATISFIED)",
        )
    remainder = value[len("SATISFIED"):]
    if (
        DECISION_NEGATION_RE.search(remainder) is not None
        or DECISION_PENDING_RE.search(remainder) is not None
        or DECISION_CONTRACTION_RE.search(remainder) is not None
        or UNBLOCK_NEGATION_RE.search(remainder) is not None
    ):
        raise PipelineError(
            "AEP-PIPE-SCOPE", issue,
            "Unblock condition records satisfaction but also negated, pending, or unresolved language",
        )


def _verify_review_prose(text: str, issue: str, block: Mapping[str, Any], historical: bool = False) -> ReviewRound:
    """The human-readable latest review round must equal the machine record."""
    review, body = _latest_review(text, issue)
    if (
        review.utc != block["round_utc"]
        or review.reviewer != block["reviewer"]
        or review.target != block["target"]
        or review.material_findings != block["open_material_findings"]
        or review.disposition != block["disposition"]
    ):
        if historical:
            raise PipelineError("AEP-PIPE-SCOPE", issue, "historical review does not match the claimed acceptance")
        raise PipelineError(
            "AEP-PIPE-REVIEW", issue,
            "prose review round does not match the durable machine-readable review record",
            2,
        )
    _verify_scope_consistent_prose(body, block["scope"], issue, "recorded review round")
    return review


@lru_cache(maxsize=512)
def _parent_effects(root: Path, commit: str) -> Tuple[Tuple[str, ...], ...]:
    """Read immutable edges once for grant, inventory and submission checks."""
    parents = _git(root, ["show", "-s", "--format=%P", commit]).stdout.split()
    if not parents:
        raise PipelineError("AEP-PIPE-SCOPE", commit, "substantive change lacks an attributable parent")
    rows = []
    for parent in parents:
        raw = _git(root, ["diff-tree", "--raw", "--no-abbrev", "--no-renames", "-r", "-z",
                          parent, commit]).stdout.split("\0")[:-1]
        for metadata, name in zip(raw[::2], raw[1::2]):
            old_mode, new_mode, old_blob, new_blob, change = metadata[1:].split()
            rows.append((parent, commit, name, old_blob, new_blob, old_mode, new_mode, change))
    return tuple(rows)


def _git_effects(root: Path, substantive: Mapping[str, Sequence[str]]) -> Set[Tuple[str, ...]]:
    return {row for c in {c for touches in substantive.values() for c in touches}
            for row in _parent_effects(root, c) if c in substantive.get(row[2], ())}


def _committed_assessment(root: Path, issue: str, path: str) -> Mapping[str, Any]:
    if not (root / path).exists():
        raise PipelineError("AEP-PIPE-SCOPE", issue, "missing independent change attribution " + path)
    committed = _git(root, ["show", "HEAD:" + path], check=False)
    text = _read_text(_resolve_owned_path(root, path), path)
    if committed.returncode or committed.stdout != text:
        raise PipelineError("AEP-PIPE-SCOPE", path, "attribution must match the committed evidence")
    return _json_load(text, path)


def _verify_inspected_history(root: Path, issue: str, source: str, head: str, path: str) -> None:
    original = _git(root, ["rev-parse", "--verify", source + ":" + issue]).stdout.strip()
    if _git(root, ["cat-file", "blob", original]).stdout != _read_text(_resolve_owned_path(root, issue), issue):
        raise PipelineError("AEP-PIPE-SCOPE", path, "current authority record differs from the inspected source")
    # Include merged side branches that forked before the inspected source.
    # An unchanged, older issue on an unrelated branch is harmless. A new
    # version introduced on that branch must itself receive assessment.
    versions = {}
    def version(revision: str) -> str:
        if revision not in versions:
            query = _git(root, ["rev-parse", "--verify", revision + ":" + issue], check=False)
            versions[revision] = query.stdout.strip() if query.returncode == 0 else ""
        return versions[revision]

    for line in _git(root, ["rev-list", "--parents", source + ".." + head]).stdout.splitlines():
        revision, *parents = line.split()
        oid = version(revision)
        if oid != original and (_is_ancestor(root, source, revision)
                                or any(version(parent) != oid for parent in parents) or not parents):
            raise PipelineError("AEP-PIPE-SCOPE", path, "unexamined authority record since independent attribution")


def _verify_assessor(root: Path, path: str, proof: Mapping[str, Any], source: str,
                     implementor: Optional[str], peer: Optional[str], earliest_utc: str) -> None:
    reviewer = _require_string(proof["reviewer"], path, "reviewer")
    contributors = _require_string_list(proof["contributors"], path, "contributors", allow_empty=False)
    if (not all(ACTOR_RE.fullmatch(label) for label in contributors + [reviewer])
            or reviewer in contributors or reviewer == implementor or peer in contributors):
        raise PipelineError("AEP-PIPE-SCOPE", path, "attribution lacks independent participants")
    _require_real_utc(proof["recorded_utc"], path, "recorded_utc")
    recorded = dt.datetime.strptime(proof["recorded_utc"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=dt.timezone.utc)
    source_time = int(_git(root, ["show", "-s", "--format=%ct", source]).stdout)
    if (proof["recorded_utc"] < earliest_utc
            or recorded.timestamp() < source_time):
        raise PipelineError("AEP-PIPE-SCOPE", path, "attribution predates its historical sources")
    proof_commit = _git(root, ["log", "-1", "--format=%ct", "HEAD", "--", path]).stdout.strip()
    if not proof_commit or recorded.timestamp() > int(proof_commit):
        raise PipelineError("AEP-PIPE-SCOPE", path, "attribution time is later than the committed record")
    _require_string(proof["basis"], path, "positive historical basis")


def _assessed_effects(proof: Mapping[str, Any], path: str, extra: Set[str]) -> Set[Tuple[str, ...]]:
    if not isinstance(proof["effects"], list) or not proof["effects"]:
        raise PipelineError("AEP-PIPE-SCOPE", path, "expected nonempty parent-relative effects")
    actual = set()
    for row in proof["effects"]:
        _require_keys(row, set(EFFECT_FIELDS) | {"basis"} | extra, path, "attributed effect")
        _require_string(row["basis"], path, "effect attribution basis")
        effect = tuple(_require_string(row[k], path, k) for k in EFFECT_FIELDS)
        if effect in actual:
            raise PipelineError("AEP-PIPE-SCOPE", path, "duplicate attributed effect")
        actual.add(effect)
    return actual


def _verify_change_attribution(root: Path, issue: str, implementor: Optional[str],
                               decision: Mapping[str, Any], decision_anchor: str,
                               review: Optional[Mapping[str, Any]], review_anchor: str,
                               substantive: Mapping[str, Sequence[str]], qualified_conditions: Set[str]) -> None:
    path = "EVIDENCE/" + Path(issue).stem + "-attribution.json"
    proof = _committed_assessment(root, issue, path)
    bindings = dict(schema="aep-change-attribution/v1", issue=issue,
                    decision_id=decision["decision_id"], decision_anchor=decision_anchor)
    if review is not None:
        bindings.update(round_id=review["round_id"], review_anchor=review_anchor, target=review["target"])
    optional = {"conditions"} if isinstance(proof, dict) and "conditions" in proof else set()
    _require_keys(proof, set(bindings) | optional | {"source", "reviewer", "contributors", "recorded_utc",
                                          "basis", "effects"}, path, "change attribution")
    if any(proof[key] != value for key, value in bindings.items()):
        raise PipelineError("AEP-PIPE-SCOPE", path, "attribution does not bind this decision and accepted round")
    source = _optional_revision(proof["source"], path, "source")
    head = _head(root)
    if not source or not _is_ancestor(root, review_anchor, source) or not _is_ancestor(root, source, head):
        raise PipelineError("AEP-PIPE-SCOPE", path, "inspected source must cover the accepted round and belong to HEAD")
    # Refuse an unexamined issue edit, including a temporary withdrawal later
    # reverted. The source commit already identifies every ancestor and blob.
    _verify_inspected_history(root, issue, source, head, path)
    _verify_assessor(root, path, proof, source, implementor, review["reviewer"] if review else None,
                     max(review["round_utc"] if review else "", decision["decided_utc"]))
    conditions = proof.get("conditions", [])
    if not isinstance(conditions, list):
        raise PipelineError("AEP-PIPE-SCHEMA", path, "conditions must be an array", 2)
    assessed = set()
    for condition in conditions:
        _require_keys(condition, {"value", "owner_condition", "separate_condition", "basis"}, path, "legacy condition")
        owner = _require_string(condition["owner_condition"], path, "satisfied owner condition")
        separate = _require_string(condition["separate_condition"], path, "separate gate")
        _require_string(condition["basis"], path, "historical condition basis")
        value = owner + " " + separate
        if not owner.endswith(".") or value != condition["value"] or value in assessed:
            raise PipelineError("AEP-PIPE-SCOPE", path, "invalid or duplicate historical condition projection")
        _verify_unblock_value(owner, path)
        assessed.add(value)
    if assessed != qualified_conditions:
        raise PipelineError("AEP-PIPE-SCOPE", path, "legacy condition lacks an exact independent assessment")
    actual = _assessed_effects(proof, path, set())
    if actual != _git_effects(root, substantive):
        raise PipelineError("AEP-PIPE-SCOPE", path, "attribution does not cover exactly the Git parent-relative changes")


def _requirement_clause(spec: str, requirement: str, path: str) -> str:
    text = _strip_fenced_blocks(spec)
    status = re.findall(r"^# Specification status[ \t]*\n(.*?)(?=^# |\Z)", text, re.M | re.S)
    if len(status) != 1:
        raise PipelineError("AEP-PIPE-SCOPE", path, "missing unique specification authority")
    fields = _metadata("# Specification status\n" + status[0], path)
    if fields.get("Status") != "ACCEPTED" or not fields.get("Human technical owner"):
        raise PipelineError("AEP-PIPE-SCOPE", path, "historical specification lacks accepted owner authority")
    clauses = re.findall(r"^- \*\*" + re.escape(requirement) + r" — .+?:\*\* (.+)$", text, re.M)
    if len(clauses) != 1:
        raise PipelineError("AEP-PIPE-SCOPE", path, "missing unique accepted requirement " + requirement)
    return clauses[0]


def _verify_requirement_effects(root: Path, entry: Mapping[str, Any], target: str,
                                implementor: Optional[str], commits: Set[str],
                                allowed_paths: Sequence[str]) -> Set[Tuple[str, ...]]:
    """Independently assessed ordinary work inheriting an accepted requirement."""
    issue = entry["issue"]
    path = "EVIDENCE/" + Path(issue).stem + "-requirement-effects.json"
    proof = _committed_assessment(root, issue, path)
    _require_keys(proof, {"schema", "issue", "from", "to", "authority", "source", "review_target",
                          "reviewer", "contributors", "recorded_utc", "basis", "grants", "effects",
                          "owner_decision"}, path, "requirement assessment")

    def refuse(detail: str) -> None:
        raise PipelineError("AEP-PIPE-SCOPE", path, detail)

    if (proof["schema"] != "aep-requirement-effects/v1"
            or any(proof[key] != entry[key] for key in ("issue", "from", "to"))):
        refuse("assessment does not bind this entry")
    source = _target_revision(root, proof["source"])
    anchor = entry["to"]
    if not _is_ancestor(root, anchor, source) or not _is_ancestor(root, source, target):
        refuse("assessed history must include the review and belong to HEAD")

    # The range tip is the original round record. Later changes to that issue
    # require registration against a new applicable acceptance. Changes to the
    # specification after the assessment require fresh inspection.
    _verify_inspected_history(root, issue, anchor, target, path)
    _verify_inspected_history(root, "PROJECT_SPEC.md", source, target, path)
    issue_at_anchor = _git(root, ["show", anchor + ":" + issue]).stdout
    peer = _tolerant_latest_review(issue_at_anchor, issue)
    _require_real_utc(peer.utc, issue, "original independent round time")
    if ACTOR_RE.fullmatch(peer.reviewer) is None:
        refuse("original round must identify exactly one named independent reviewer")
    if (peer.disposition != "APPROVED" or peer.material_findings or peer.reviewer == implementor
            or proof["review_target"] != peer.target or peer.target not in commits
            or peer.target == anchor or not _is_ancestor(root, peer.target, anchor)):
        refuse("assessment requires the applicable independent APPROVED/0 round on an earlier target")
    heading = peer.utc + " — " + peer.reviewer
    _require_original_heading(root, issue, anchor, heading)
    _verify_assessor(root, path, proof, source, implementor, peer.reviewer, peer.utc)

    authority = proof["authority"]
    if authority not in ("HUMAN", "AGENT"):
        refuse("unknown ordinary authority class")
    owner = proof["owner_decision"]
    owner_anchor = None
    decision_heading = None
    if authority == "HUMAN":
        _require_keys(owner, {"anchor", "paragraph"}, path, "original human decision")
        owner_anchor = _target_revision(root, owner["anchor"])
        _require_string(owner["paragraph"], path, "original positive owner decision")
        origin = _strip_fenced_blocks(_git(root, ["show", owner_anchor + ":" + issue]).stdout)
        headings = list(DECISION_HEADING_RE.finditer(origin))
        if len(headings) != 1:
            refuse("owner anchor must contain the unique dated decision")
        decision_heading = headings[0].group(0)
        _require_real_utc(headings[0].group("utc"), path, "original decision time")
        _require_original_heading(root, issue, owner_anchor, decision_heading)
    elif owner is not None:
        refuse("inherited authority cannot introduce a human decision")

    # Inspect every historical change to the owning issue, including merged
    # sides. Never use ordinary assessment to downgrade a native decision.
    introduction = _issue_introduction(root, issue, path)
    stages = set(_git(root, ["rev-list", "--full-history", "-m", "--no-renames",
                             introduction + ".." + source, "--", issue]).stdout.split())
    cited = _intervening_metadata(issue_at_anchor, issue)
    if cited.get("Status") != "CLOSED":
        refuse("ordinary work needs a closed owning issue at its acceptance anchor")
    requirements = re.sub(r"([A-Z]+)-(\d+)/(\d+)", r"\1-\2 \1-\3", cited.get("Requirements", ""))
    historical = set()
    for revision in stages | {introduction, anchor}:
        version = _git(root, ["show", revision + ":" + issue], check=False)
        if version.returncode:
            refuse("ordinary issue was removed from its assessed history")
        narrative = _strip_fenced_blocks(version.stdout)
        meta = _intervening_metadata(version.stdout, issue)
        if (meta.get("ID") != Path(issue).stem or meta.get("Authority") != authority
                or meta.get("Review") != "INDEPENDENT"
                or any(token in narrative for token in (DECISION_BLOCK_BEGIN, DECISION_BLOCK_END,
                                                        REVIEW_BLOCK_BEGIN, REVIEW_BLOCK_END))):
            refuse("ordinary assessment conflicts with the historical issue identity or decision class")
        applicable = not owner_anchor or _is_ancestor(root, owner_anchor, revision) or decision_heading in narrative.splitlines()
        if applicable and UNBLOCK_FIELD_RE.search(narrative):
            _verify_unblock_value(_unblock_value(version.stdout, issue), issue)
        if owner_anchor and applicable:
            headings = list(DECISION_HEADING_RE.finditer(narrative))
            if len(headings) != 1 or headings[0].group(0) != decision_heading:
                refuse("missing unique original owner decision")
            body = _decision_prose_body(narrative, headings[0]).strip().split("\n\n")[0]
            _verify_decision_effect(body, issue, "original ordinary decision")
            if (body != owner["paragraph"] or not (meta.get("Owner") or "").startswith("human:")
                    or not _decision_attributed(body, meta["Owner"], meta)):
                refuse("original positive owner paragraph differs at an applicable revision")
        historical.add(revision)
    if owner_anchor and owner_anchor not in historical:
        refuse("original decision must be anchored to an issue change")

    grants = proof["grants"]
    if not isinstance(grants, dict) or not grants:
        refuse("missing original accepted requirements")
    for grant in grants.values():
        _require_keys(grant, {"anchor", "requirement", "quote"}, path, "source grant")
        _target_revision(root, grant["anchor"])
        requirement = _require_string(grant["requirement"], path, "requirement")
        if not re.fullmatch(r"[A-Z][A-Z0-9]*-[0-9]+", requirement):
            refuse("invalid requirement identifier")
        if not re.search(r"(?<![A-Z0-9-])" + re.escape(requirement) + r"(?![A-Z0-9-])", requirements):
            refuse("owning issue does not cite the accepted requirement")
        _require_string(grant["quote"], path, "positive historical requirement text")

    effects = _assessed_effects(proof, path, {"grant"})
    touches: Dict[str, List[str]] = {}
    uses: Dict[str, Set[str]] = {}
    effect_records = {}
    for row in proof["effects"]:
        c, name = row["commit"], row["path"]
        if c not in commits or _path_allowed(name, allowed_paths):
            refuse("assessed effect falls outside the entry or inside the attempt allowlist")
        if not _is_ancestor(root, introduction, c) or (owner_anchor and not _is_ancestor(root, owner_anchor, c)):
            refuse("issue or owner decision postdates an assessed effect")
        if not _is_ancestor(root, c, peer.target) and (c != anchor or name != issue):
            refuse("an effect falls outside the reviewed target or its own review record")
        grant_id = _require_string(row["grant"], path, "effect grant")
        if grant_id not in grants:
            refuse("effect lacks an original accepted requirement")
        if c not in effect_records:
            effect_records[c] = _intervening_metadata(_git(root, ["show", c + ":" + issue]).stdout, issue)
        meta = effect_records[c]
        if meta.get("Status") not in RESOLVED_ISSUE_STATUSES:
            refuse("ordinary issue is blocked at the claimed effect")
        if authority == "AGENT":
            original = re.sub(r"([A-Z]+)-(\d+)/(\d+)", r"\1-\2 \1-\3", meta.get("Requirements", ""))
            if grants[grant_id]["requirement"] not in re.findall(r"[A-Z][A-Z0-9]*-[0-9]+", original):
                refuse("inherited requirement is absent at the claimed effect")
        uses.setdefault(grant_id, set()).add(c)
        touches.setdefault(name, []).append(c)

    if set(uses) != set(grants) or set(entry["paths"]) != set(touches):
        refuse("declared paths or grants differ from the assessed effects")
    if not effects <= _git_effects(root, touches):
        refuse("assessment differs from the actual Git parent-relative effects")
    for identifier, revisions in uses.items():
        grant = grants[identifier]
        start = grant["anchor"]
        # The grant anchor must introduce the cited text in this accepted
        # clause. A later note or restoration cannot shorten the audit window.
        parents = _git(root, ["show", "-s", "--format=%P", start]).stdout.split()
        if parents:
            older = _git(root, ["log", "--full-history", "-m", "--no-renames", "--format=%H",
                                "-S" + grant["quote"], *parents, "--", "PROJECT_SPEC.md"]).stdout.split()
            for prior in set(parents + older):
                previous = _git(root, ["show", prior + ":PROJECT_SPEC.md"], check=False)
                if previous.returncode or grant["quote"] not in previous.stdout:
                    continue
                try:
                    clause = _requirement_clause(previous.stdout, grant["requirement"], path)
                except PipelineError:
                    continue
                if grant["quote"] in clause:
                    refuse("requirement anchor skips an earlier version of the accepted grant")
        snapshots = {start}
        for c in revisions:
            if not _is_ancestor(root, start, c):
                refuse("accepted requirement postdates effect")
            snapshots.add(c)
            snapshots.update(_git(root, ["rev-list", "--full-history", start + ".." + c,
                                         "--", "PROJECT_SPEC.md"]).stdout.split())
        for c in snapshots:
            spec = _git(root, ["show", c + ":PROJECT_SPEC.md"]).stdout
            if grant["quote"] not in _requirement_clause(spec, grant["requirement"], path):
                refuse("accepted requirement text is absent during the attributed work")
    return effects


def _verify_intervening_entry(
    context: Context,
    implementor: Optional[str],
    entry: Mapping[str, Any],
    target: str,
    registry_path: str,
    allowed_paths: Sequence[str],
) -> Dict[str, Any]:
    """Verify one registered intervening-authority range; fail closed.

    An entry is usable only when its owning issue is a distinct issue with
    durably recorded HUMAN authority and a resolved (non-BLOCKED) status, its
    exclusion scope is bound to a durable, effective, machine-readable owner
    decision and — for independently reviewed records — a durable
    machine-readable APPROVED review round, each anchored to a commit whose
    content records exactly that fact, and every substantive path touched
    inside the range is declared, covered by both durable scopes, and committed
    no earlier than the decision anchor. Anything ambiguous — provenance,
    review records, ownership, or coverage — refuses.
    """
    issue = entry["issue"]
    _safe_relative(issue, registry_path, "intervening-authority issue")
    if not issue.startswith("ISSUES/") or not issue.endswith(".md"):
        raise PipelineError("AEP-PIPE-SCOPE", registry_path, "intervening authority must be owned by a repository issue path")
    if issue == registry_path:
        raise PipelineError("AEP-PIPE-SCOPE", registry_path, "a milestone cannot register itself as intervening authority")
    text = _read_text(_resolve_owned_path(context.root, issue), issue)
    metadata = _intervening_metadata(text, issue)
    if "assessment" not in entry and metadata.get("Authority") != "HUMAN":
        raise PipelineError("AEP-PIPE-SCOPE", issue, "intervening work lacks durably recorded human authority")
    review_class = metadata.get("Review")
    if review_class not in {"INDEPENDENT", "SELF"}:
        raise PipelineError("AEP-PIPE-SCOPE", issue, "intervening issue Review must be INDEPENDENT or SELF")
    if metadata.get("Status") not in RESOLVED_ISSUE_STATUSES:
        raise PipelineError(
            "AEP-PIPE-SCOPE", issue,
            "intervening issue must record an unambiguous resolved status (one of {}; missing, BLOCKED, or unrecognized values refuse)".format(
                ", ".join(sorted(RESOLVED_ISSUE_STATUSES))
            ),
        )
    base, tip = entry["from"], entry["to"]
    if base == tip or not _is_ancestor(context.root, base, tip):
        raise PipelineError("AEP-PIPE-SCOPE", registry_path, "intervening range {}..{} is not ancestor-ordered".format(base[:12], tip[:12]))
    if not _is_ancestor(context.root, tip, target):
        raise PipelineError("AEP-PIPE-SCOPE", registry_path, "intervening range tip {} is not an ancestor of the target".format(tip[:12]))
    commits = set(_git(context.root, ["rev-list", "{}..{}".format(base, tip)]).stdout.splitlines())
    if not commits:
        raise PipelineError("AEP-PIPE-SCOPE", registry_path, "intervening range {}..{} is empty".format(base[:12], tip[:12]))
    provenance = {"issue": issue, "from": base, "to": tip, "review": review_class}
    if "assessment" in entry:
        effects = _verify_requirement_effects(context.root, entry, target, implementor, commits, allowed_paths)
        return dict(provenance, effects=effects)
    commit_paths = {commit: set(_commit_paths(context.root, commit)) for commit in commits}
    declared = list(entry["paths"])

    # The machine-readable owner decision — not the prose — carries the
    # authority facts. It must be EFFECTIVE and anchored to a durable commit
    # whose content records exactly this decision.
    decision = _parse_authority_decision(text, issue)
    if decision["state"] != "EFFECTIVE":
        raise PipelineError(
            "AEP-PIPE-SCOPE", issue,
            "recorded owner decision is not EFFECTIVE (state {})".format(decision["state"]),
        )
    decision_anchor = _block_anchor(context.root, issue, decision["decision_id"], decision["recorded_commit"], "authority-decision")
    if not _is_ancestor(context.root, decision_anchor, tip):
        raise PipelineError(
            "AEP-PIPE-SCOPE", issue,
            "the owner decision's anchor commit is not an ancestor of the registered range tip",
        )
    qualified_conditions, needs_self_assessment = _verify_record_history(context.root, issue, decision_anchor, target, decision, "decision", review_class)
    _verify_decision_prose(text, issue, decision, metadata)
    _verify_unblock_value(_unblock_value(text, issue), issue)

    if review_class == "INDEPENDENT":
        if not declared:
            raise PipelineError("AEP-PIPE-SCOPE", registry_path, "independent intervening entry must declare its exclusion scope")
        review_block = _parse_review_round_block(text, issue)
        if review_block["disposition"] != "APPROVED" or review_block["open_material_findings"] != 0:
            raise PipelineError("AEP-PIPE-SCOPE", issue, "intervening work is not independently APPROVED with zero open material findings")
        if review_block["reviewer"] == implementor:
            raise PipelineError("AEP-PIPE-SCOPE", issue, "intervening review label equals the current implementor label")
        review_anchor = _block_anchor(context.root, issue, review_block["round_id"], review_block["recorded_commit"], "review-round")
        if not _is_ancestor(context.root, review_block["target"], review_anchor):
            raise PipelineError("AEP-PIPE-SCOPE", issue, "the review record's anchor predates its reviewed target")
        if not _is_ancestor(context.root, review_anchor, tip):
            raise PipelineError("AEP-PIPE-SCOPE", issue, "the review record's anchor is not an ancestor of the registered range tip")
        review = _verify_review_prose(text, issue, review_block)
        _verify_record_history(context.root, issue, review_anchor, target, review_block, "review", review_class)
        if not _is_ancestor(context.root, base, review.target) or not _is_ancestor(context.root, review.target, tip):
            raise PipelineError("AEP-PIPE-SCOPE", issue, "reviewed target is not within the intervening range")
        for commit in _git(context.root, ["rev-list", "{}..{}".format(review.target, tip)]).stdout.splitlines():
            unsafe = [
                name for name in _commit_paths(context.root, commit)
                if name != issue and name not in RECORD_KEEPING_PATHS and not name.startswith("EVIDENCE/")
            ]
            if unsafe:
                raise PipelineError(
                    "AEP-PIPE-SCOPE", issue,
                    "post-review commits in the intervening range touch non-record paths: {}".format(", ".join(sorted(unsafe))),
                )
        substantive: Dict[str, List[str]] = {}
        for commit in sorted(commits):
            for name in commit_paths[commit]:
                if (
                    name == issue
                    or name in RECORD_KEEPING_PATHS
                    or name.startswith("EVIDENCE/")
                    or (name.startswith("ISSUES/") and name.endswith(".md"))
                    or _path_allowed(name, allowed_paths)
                ):
                    continue
                substantive.setdefault(name, []).append(commit)
        if any(spec.endswith("/") for spec in declared):
            raise PipelineError(
                "AEP-PIPE-SCOPE", registry_path,
                "declared intervening paths must be exact files, not directory prefixes",
            )
        derived = sorted(substantive)
        if sorted(declared) != derived:
            raise PipelineError(
                "AEP-PIPE-SCOPE", registry_path,
                "declared exclusion scope {} does not equal the range's Git-derived substantive work {}".format(
                    sorted(declared), derived
                ),
            )
        # Git equality proves only what the range touched. The declared scope
        # must additionally be covered by the durable authority itself: the
        # effective owner decision's scope and the independent review's scope.
        if not set(declared) <= set(decision["scope"]):
            raise PipelineError(
                "AEP-PIPE-SCOPE", issue,
                "declared exclusion scope exceeds the owner-authorized scope of the durable decision record",
            )
        if not set(declared) <= set(review_block["scope"]):
            raise PipelineError(
                "AEP-PIPE-SCOPE", issue,
                "declared exclusion scope exceeds the independently reviewed scope of the durable review record",
            )
        # Substantive work inside the range must not predate the durable
        # authority that covers it: every touching commit descends from both
        # the authority record's introduction and the decision's anchor.
        introduction = _issue_introduction(context.root, issue, registry_path)
        if not _is_ancestor(context.root, introduction, tip):
            raise PipelineError(
                "AEP-PIPE-SCOPE", issue,
                "the authority record's introduction commit is not an ancestor of the registered range tip",
            )
        for commit in sorted({commit for touching in substantive.values() for commit in touching}):
            if not _is_ancestor(context.root, introduction, commit):
                raise PipelineError(
                    "AEP-PIPE-SCOPE", issue,
                    "substantive range commit {} predates the authority record's introduction {}".format(
                        commit[:12], introduction[:12]
                    ),
                )
            if not _is_ancestor(context.root, decision_anchor, commit):
                raise PipelineError(
                    "AEP-PIPE-SCOPE", issue,
                    "substantive range commit {} predates the effective owner decision's anchor {}".format(
                        commit[:12], decision_anchor[:12]
                    ),
                )
        _verify_change_attribution(context.root, issue, implementor, decision, decision_anchor,
                                   review_block, review_anchor, substantive, qualified_conditions)
        excludable = declared + [issue]
    else:
        if declared:
            raise PipelineError("AEP-PIPE-SCOPE", registry_path, "self-reviewed authority records may not declare substantive exclusion paths")
        if decision["scope"]:
            raise PipelineError("AEP-PIPE-SCOPE", issue, "self-reviewed authority records may not authorize substantive paths")
        # A self-reviewed authority record owns no substantive repository paths:
        # only its own issue file may be excluded through it.
        if needs_self_assessment:
            touches = [c for c in commits if issue in commit_paths[c]]
            _verify_change_attribution(context.root, issue, implementor, decision, decision_anchor,
                                       None, tip, {issue: touches}, qualified_conditions)
        excludable = [issue]
    touches = {name: [c for c in commits if name in commit_paths[c]] for name in excludable}
    return dict(provenance, commits=commits, excludable=excludable, effects=_git_effects(context.root, touches))



def _verify_target_scope(context: Context, milestone: Milestone, state: Mapping[str, Any], target: str) -> List[Dict[str, Any]]:
    if target != _head(context.root):
        raise PipelineError("AEP-PIPE-TARGET", ".git", "submission target must equal current HEAD")
    base = state["base_revision"]
    ancestor = _git(context.root, ["merge-base", "--is-ancestor", base, target], check=False)
    if ancestor.returncode != 0:
        raise PipelineError("AEP-PIPE-TARGET", ".git", "base_revision is not an ancestor of target")
    # A present registry is validated on every submission, in-scope or not:
    # malformed or unverifiable entries are never silently ignored.
    entries = [
        _verify_intervening_entry(
            context, state["implementor"], entry, target, milestone.issue,
            milestone.raw["allowed_paths"],
        )
        for entry in _parse_intervening_registry(context.issue_texts[milestone.milestone_id], milestone.issue)
    ]
    owners = {}
    for index, entry in enumerate(entries):
        for effect in entry["effects"]:
            if effect in owners:
                raise PipelineError("AEP-PIPE-SCOPE", milestone.issue,
                                    "intervening entries claim overlapping exclusion scope at {}:{}".format(effect[1], effect[2]))
            owners[effect] = index
    # Inspect every edge, including reverted edits and merge resolutions whose
    # path disappears from the endpoint diff.
    touches: Dict[str, List[str]] = {}
    for commit in _git(context.root, ["rev-list", base + ".." + target]).stdout.splitlines():
        for name in _commit_paths(context.root, commit):
            if not _path_allowed(name, milestone.raw["allowed_paths"]):
                touches.setdefault(name, []).append(commit)
    effects = _git_effects(context.root, touches)
    uncovered = sorted({effect[2] for effect in effects if effect not in owners})
    if uncovered:
        raise PipelineError("AEP-PIPE-SCOPE", ".git",
                            "target changes paths outside milestone scope: {}".format(", ".join(uncovered)))
    exclusions = []
    for name, commits in sorted(touches.items()):
        rows = sorted(effect for effect in effects if effect[2] == name)
        indices = sorted({owners[row] for row in rows})
        covering = [{k: entries[i][k] for k in ("issue", "from", "to", "review")} for i in indices]
        exclusions.append({"path": name, "touching_commits": sorted(commits), "covering": covering,
                           "effects": [dict(zip(EFFECT_FIELDS, row), covering_index=indices.index(owners[row]))
                                       for row in rows]})
    spec_at_target = _git(context.root, ["show", "{}:PROJECT_SPEC.md".format(target)]).stdout
    target_milestones = _parse_contract_text(spec_at_target, "{}:PROJECT_SPEC.md".format(target))
    target_by_id = {item.milestone_id: item for item in target_milestones}
    target_contract = target_by_id.get(milestone.milestone_id)
    if target_contract is None or target_contract.digest != milestone.digest:
        raise PipelineError("AEP-PIPE-AUTH", "PROJECT_SPEC.md", "target does not contain the accepted milestone contract digest")
    return exclusions


def _bounded_output(value: str, limit: int = 16384) -> Tuple[str, bool]:
    if len(value.encode("utf-8")) <= limit:
        return value, False
    encoded = value.encode("utf-8")[:limit]
    return encoded.decode("utf-8", errors="replace"), True


def _run_checks(root: Path, milestone: Milestone) -> Tuple[List[Dict[str, Any]], bool]:
    records: List[Dict[str, Any]] = []
    all_passed = True
    environment = os.environ.copy()
    sensitive_fragments = (
        "TOKEN", "SECRET", "PASSWORD", "PASSWD", "CREDENTIAL", "API_KEY",
        "PRIVATE_KEY", "ACCESS_KEY", "SESSION", "COOKIE", "AUTH",
    )
    for name in list(environment):
        if any(fragment in name.upper() for fragment in sensitive_fragments):
            environment.pop(name, None)
    environment["PYTHONDONTWRITEBYTECODE"] = "1"
    for check in milestone.raw["acceptance_checks"]:
        record: Dict[str, Any] = {
            "id": check["id"],
            "argv": check["argv"],
            "timeout_seconds": check["timeout_seconds"],
            "exit_code": None,
            "timed_out": False,
            "stdout": "",
            "stderr": "",
            "stdout_truncated": False,
            "stderr_truncated": False,
        }
        try:
            result = subprocess.run(
                check["argv"], cwd=str(root), shell=False, env=environment,
                stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,
                check=False, timeout=check["timeout_seconds"],
            )
            record["exit_code"] = result.returncode
            record["stdout"], record["stdout_truncated"] = _bounded_output(result.stdout)
            record["stderr"], record["stderr_truncated"] = _bounded_output(result.stderr)
            if result.returncode != 0:
                all_passed = False
        except subprocess.TimeoutExpired as error:
            record["timed_out"] = True
            stdout = error.stdout.decode("utf-8", errors="replace") if isinstance(error.stdout, bytes) else (error.stdout or "")
            stderr = error.stderr.decode("utf-8", errors="replace") if isinstance(error.stderr, bytes) else (error.stderr or "")
            record["stdout"], record["stdout_truncated"] = _bounded_output(stdout)
            record["stderr"], record["stderr_truncated"] = _bounded_output(stderr)
            all_passed = False
        except OSError as error:
            record["stderr"] = "{}: {}".format(type(error).__name__, error)
            all_passed = False
        records.append(record)
    return records, all_passed


def _repository_postconditions(context: Context, milestone: Milestone, target: str) -> Tuple[List[Dict[str, str]], bool]:
    records: List[Dict[str, str]] = []

    def record(check_id: str, path: str, passed: bool, detail: str) -> None:
        records.append({
            "id": check_id,
            "path": path,
            "result": "PASS" if passed else "FAIL",
            "detail": detail,
        })

    try:
        observed_head = _head(context.root)
        record(
            "head-unchanged", ".git", observed_head == target,
            "HEAD matches submitted target" if observed_head == target else "HEAD changed after accepted commands",
        )
    except PipelineError as error:
        record("head-unchanged", error.path, False, error.message)

    try:
        changed, ignored = _worktree_paths(context.root, include_ignored=True)
        clean = not changed and not ignored
        detail = "working tree has no tracked, untracked, or ignored artifacts"
        if not clean:
            portions = []
            if changed:
                portions.append("changed={}".format(", ".join(changed[:8])))
            if ignored:
                portions.append("ignored={}".format(", ".join(ignored[:8])))
            detail = "; ".join(portions)
        record("worktree-clean", ".git", clean, detail)
    except PipelineError as error:
        record("worktree-clean", error.path, False, error.message)

    try:
        specification_bytes = _read_bytes(context.root / "PROJECT_SPEC.md", "PROJECT_SPEC.md")
        unchanged = specification_bytes == context.specification_bytes
        record(
            "authority-source-unchanged", "PROJECT_SPEC.md", unchanged,
            "authority source bytes are unchanged" if unchanged else "authority source bytes changed during accepted commands",
        )
    except PipelineError as error:
        record("authority-source-unchanged", error.path, False, error.message)

    try:
        issue_bytes = _read_bytes(context.root / milestone.issue, milestone.issue)
        unchanged = issue_bytes == context.issue_bytes[milestone.milestone_id]
        record(
            "issue-source-unchanged", milestone.issue, unchanged,
            "owning issue bytes are unchanged" if unchanged else "owning issue bytes changed during accepted commands",
        )
    except PipelineError as error:
        record("issue-source-unchanged", error.path, False, error.message)

    return records, all(item["result"] == "PASS" for item in records)


def _atomic_write(path: Path, data: bytes, replace: bool) -> None:
    if not replace and path.exists():
        raise PipelineError("AEP-PIPE-IO", path.as_posix(), "refusing to overwrite existing evidence", 2)
    old_mode = path.stat().st_mode & 0o777 if replace and path.exists() else 0o644
    descriptor = -1
    temporary_name = ""
    try:
        descriptor, temporary_name = tempfile.mkstemp(prefix=".aep-pipeline-", dir=str(path.parent))
        os.fchmod(descriptor, old_mode)
        with os.fdopen(descriptor, "wb") as stream:
            descriptor = -1
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
        if not replace and path.exists():
            raise PipelineError("AEP-PIPE-IO", path.as_posix(), "evidence path appeared concurrently", 2)
        os.replace(temporary_name, str(path))
        temporary_name = ""
    except PipelineError:
        raise
    except OSError as error:
        raise PipelineError("AEP-PIPE-IO", path.as_posix(), "atomic write failed: {}".format(error), 2)
    finally:
        if descriptor >= 0:
            os.close(descriptor)
        if temporary_name:
            try:
                os.unlink(temporary_name)
            except OSError:
                pass


def _write_verification_evidence(
    context: Context,
    milestone: Milestone,
    state: Mapping[str, Any],
    target: str,
    actor: str,
    checks: List[Dict[str, Any]],
    repository_postconditions: List[Dict[str, str]],
    passed: bool,
    utc: str,
    scope_exclusions: Optional[List[Dict[str, Any]]] = None,
) -> str:
    stamp = utc.replace("-", "").replace(":", "")
    name = "EVIDENCE-{}-{}-attempt-{}.json".format(stamp, _slug(milestone.milestone_id), state["attempt"])
    relative = "EVIDENCE/" + name
    payload = {
        "schema": EVIDENCE_SCHEMA,
        "id": name[:-5],
        "recorded_utc": utc,
        "participant": actor,
        "milestone_id": milestone.milestone_id,
        "authority_digest": milestone.digest,
        "base_revision": state["base_revision"],
        "target_revision": target,
        "environment": {
            "python": sys.version.split()[0],
            "platform": sys.platform,
        },
        "structural_validator": {"result": "PASS", "finding_count": 0},
        "checks": checks,
        "repository_postconditions": repository_postconditions,
        "scope_exclusions": scope_exclusions or [],
        "result": "PASS" if passed else "FAIL",
        "limitations": [
            "Participant labels are recorded assertions, not authenticated identities.",
            "Passing deterministic checks does not establish semantic correctness or review adequacy.",
        ],
    }
    encoded = (json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=True) + "\n").encode("utf-8")
    evidence_directory = _evidence_directory(context.root)
    _atomic_write(evidence_directory / name, encoded, replace=False)
    return relative


def _replace_metadata(text: str, field: str, value: str, path: str) -> str:
    pattern = re.compile(r"^- \*\*" + re.escape(field) + r":\*\*.*$", re.MULTILINE)
    matches = list(pattern.finditer(text))
    if len(matches) != 1:
        raise PipelineError("AEP-PIPE-SCHEMA", path, "metadata field {!r} must appear exactly once".format(field), 2)
    return pattern.sub("- **{}:** `{}`".format(field, value), text, count=1)


def _replace_state_block(text: str, state: Mapping[str, Any], path: str) -> str:
    start = text.index(STATE_BEGIN)
    finish = text.index(STATE_END, start) + len(STATE_END)
    replacement = STATE_BEGIN + "\n```json\n" + json.dumps(state, ensure_ascii=False, indent=2) + "\n```\n" + STATE_END
    return text[:start] + replacement + text[finish:]


def _section_bounds(text: str, heading: str, path: str) -> Tuple[int, int]:
    marker = "## " + heading
    matches = list(re.finditer(r"^" + re.escape(marker) + r"[ \t]*$", text, re.MULTILINE))
    if len(matches) != 1:
        raise PipelineError("AEP-PIPE-SCHEMA", path, "section {!r} must appear exactly once".format(heading), 2)
    body_start = matches[0].end()
    if body_start < len(text) and text[body_start] == "\n":
        body_start += 1
    next_heading = re.search(r"^## ", text[body_start:], re.MULTILINE)
    end = len(text) if next_heading is None else body_start + next_heading.start()
    return body_start, end


def _append_prose_line(text: str, heading: str, line: str, path: str) -> str:
    _, end = _section_bounds(text, heading, path)
    prefix = text[:end].rstrip()
    suffix = text[end:].lstrip("\n")
    separator = "\n\n" if suffix else "\n"
    return prefix + "\n\n" + line + separator + suffix


def _append_activity(text: str, utc: str, actor: str, source: str, target: str, reason: str, path: str) -> str:
    safe_reason = reason.replace("|", "\\|").replace("\n", " ")
    line = "| `{}` | `{}` | `{}` | `{}` | {} |".format(utc, actor, source, target, safe_reason)
    body_start, end = _section_bounds(text, "Activity history", path)
    rows = [candidate for candidate in text[body_start:end].splitlines() if candidate.strip()]
    if not rows or any(not candidate.startswith("|") for candidate in rows):
        raise PipelineError("AEP-PIPE-SCHEMA", path, "Activity history must contain only a Markdown table", 2)
    suffix = text[end:].lstrip("\n")
    separator = "\n\n" if suffix else "\n"
    return text[:body_start] + "\n" + "\n".join(rows + [line]) + separator + suffix


def _updated_issue_text(
    context: Context,
    milestone: Milestone,
    state: Dict[str, Any],
    source: str,
    target: str,
    actor: str,
    utc: str,
    reason: str,
    evidence: Optional[str] = None,
    blocker: Optional[Tuple[str, str]] = None,
    resolved_blocker: Optional[str] = None,
) -> str:
    text = context.issue_texts[milestone.milestone_id]
    text = _replace_metadata(text, "Status", ISSUE_STATUS[target], milestone.issue)
    text = _replace_metadata(text, "Updated UTC", utc, milestone.issue)
    text = _replace_state_block(text, state, milestone.issue)
    if evidence is not None:
        line = "- **Pipeline verification `{}`:** [`{}`](../{}) — deterministic structural and accepted-command gates passed for `{}`.".format(
            utc, evidence, evidence, state["target_revision"]
        )
        text = _append_prose_line(text, "Verification", line, milestone.issue)
    if blocker is not None:
        blocker_path, condition = blocker
        replacements = {
            "Blocked from": source,
            "Blocker": "Linked human-authority issue {}".format(blocker_path),
            "Unblock owner": "Human technical owner",
            "Unblock condition": condition,
        }
        for field, value in replacements.items():
            pattern = re.compile(r"^- \*\*" + re.escape(field) + r":\*\*.*$", re.MULTILINE)
            if len(pattern.findall(text)) != 1:
                raise PipelineError("AEP-PIPE-SCHEMA", milestone.issue, "blocker field {!r} must appear exactly once".format(field), 2)
            text = pattern.sub("- **{}:** `{}`".format(field, value), text, count=1)
    if resolved_blocker is not None:
        replacements = {
            "Blocked from": "NOT BLOCKED",
            "Blocker": "NONE (resolved human-authority issue {})".format(resolved_blocker),
            "Unblock owner": "NONE",
            "Unblock condition": "NONE",
        }
        for field, value in replacements.items():
            pattern = re.compile(r"^- \*\*" + re.escape(field) + r":\*\*.*$", re.MULTILINE)
            if len(pattern.findall(text)) != 1:
                raise PipelineError("AEP-PIPE-SCHEMA", milestone.issue, "blocker field {!r} must appear exactly once".format(field), 2)
            text = pattern.sub("- **{}:** `{}`".format(field, value), text, count=1)
    text = _append_activity(
        text, utc, actor, ISSUE_STATUS[source], ISSUE_STATUS[target],
        "Pipeline {} -> {}. {}".format(source, target, reason), milestone.issue,
    )
    if not text.endswith("\n"):
        text += "\n"
    return text


def _append_event(state: Dict[str, Any], source: str, target: str, actor: str, utc: str, reason: str) -> None:
    state["state"] = target
    state["events"].append({
        "sequence": len(state["events"]) + 1,
        "utc": utc,
        "actor": actor,
        "from": source,
        "to": target,
        "reason": reason,
    })


def _parse_latest_review(text: str, path: str) -> ReviewRound:
    section_start = text.find("## Independent review rounds")
    if section_start < 0:
        raise PipelineError("AEP-PIPE-REVIEW", path, "Independent review rounds section is missing", 2)
    section_end = text.find("\n## ", section_start + 1)
    section = text[section_start:] if section_end < 0 else text[section_start:section_end]
    headings = list(REVIEW_HEADING_RE.finditer(section))
    if not headings:
        raise PipelineError("AEP-PIPE-REVIEW", path, "no durable independent review round is recorded")
    heading = headings[-1]
    body = section[heading.end():]

    def field(name: str) -> str:
        pattern = re.compile(r"^- \*\*" + re.escape(name) + r":\*\*\s+`?(?P<value>[^`\n]+)`?\s*$", re.MULTILINE)
        matches = list(pattern.finditer(body))
        if len(matches) != 1:
            raise PipelineError("AEP-PIPE-REVIEW", path, "latest review must contain exactly one {!r} field".format(name), 2)
        return matches[0].group("value").strip()

    target = field("Reviewed target")
    if FULL_REVISION_RE.fullmatch(target) is None:
        raise PipelineError("AEP-PIPE-REVIEW", path, "reviewed target must be a full lowercase Git revision", 2)
    material_text = field("Open material findings")
    if not re.fullmatch(r"\d+", material_text):
        raise PipelineError("AEP-PIPE-REVIEW", path, "open material findings must be a nonnegative integer", 2)
    disposition = field("Disposition")
    if disposition not in DISPOSITIONS:
        raise PipelineError("AEP-PIPE-REVIEW", path, "unsupported disposition {!r}".format(disposition), 2)
    return ReviewRound(
        utc=heading.group("utc"), reviewer=heading.group("reviewer").strip(),
        target=target, material_findings=int(material_text), disposition=disposition,
    )


def _closure_complete(text: str, path: str) -> None:
    start = text.find("## Closure checklist")
    if start < 0:
        raise PipelineError("AEP-PIPE-REVIEW", path, "Closure checklist section is missing", 2)
    body = text[start:]
    boxes = re.findall(r"^- \[(?P<mark>[ xX])\] ", body, re.MULTILINE)
    if not boxes or any(mark == " " for mark in boxes):
        raise PipelineError("AEP-PIPE-REVIEW", path, "all closure checklist items must be checked before acceptance")


def _post_target_drift(context: Context, milestone: Milestone, target: str) -> None:
    head = _head(context.root)
    if head == target:
        return
    names = _git(context.root, ["diff", "--name-only", "{}..{}".format(target, head)]).stdout.splitlines()
    safe_exact = {milestone.issue, "HANDOFF.md", "HUMAN_CHECKPOINT.md"}
    unsafe = []
    for name in names:
        record_only = name in safe_exact or name.startswith("EVIDENCE/") or (
            name.startswith("ISSUES/") and name.endswith(".md") and name != "ISSUES/TEMPLATE.md"
        )
        if not record_only:
            unsafe.append(name)
    if unsafe:
        raise PipelineError("AEP-PIPE-TARGET", ".git", "implementation changed after reviewed target: {}".format(", ".join(sorted(unsafe))))


def _human_blocker(root: Path, relative: str) -> Tuple[str, str]:
    _safe_relative(relative, "command", "blocker issue")
    if not relative.startswith("ISSUES/") or not relative.endswith(".md"):
        raise PipelineError("AEP-PIPE-BLOCKER", relative, "blocker must be a repository issue path")
    path = _resolve_owned_path(root, relative)
    text = _read_text(path, relative)
    metadata = _metadata(text, relative)
    if metadata.get("Status") != "BLOCKED" or metadata.get("Authority") != "HUMAN":
        raise PipelineError("AEP-PIPE-BLOCKER", relative, "blocker issue must have Status BLOCKED and Authority HUMAN")
    match = re.search(r"^- \*\*Unblock condition:\*\*\s+`?(?P<value>[^`\n]+)`?\s*$", text, re.MULTILINE)
    if match is None or match.group("value").strip().upper() in {"", "NONE", "UNKNOWN", "PENDING"}:
        raise PipelineError("AEP-PIPE-BLOCKER", relative, "blocker issue needs a nonempty observable Unblock condition")
    return relative, match.group("value").strip()


def _human_blocker_resolved(root: Path, relative: str) -> Tuple[str, str]:
    _safe_relative(relative, "command", "blocker issue")
    if not relative.startswith("ISSUES/") or not relative.endswith(".md"):
        raise PipelineError("AEP-PIPE-BLOCKER", relative, "blocker must be a repository issue path")
    path = _resolve_owned_path(root, relative)
    text = _read_text(path, relative)
    metadata = _metadata(text, relative)
    if metadata.get("Authority") != "HUMAN":
        raise PipelineError("AEP-PIPE-BLOCKER", relative, "blocker issue must have Authority HUMAN")
    if metadata.get("Status") in {None, "BLOCKED"}:
        raise PipelineError("AEP-PIPE-BLOCKER", relative, "blocker issue must record the owner decision (Status no longer BLOCKED) before the milestone may resume")
    match = re.search(r"^- \*\*Unblock condition:\*\*\s+`?(?P<value>[^`\n]+)`?\s*$", text, re.MULTILINE)
    if match is None or match.group("value").strip().upper() in {"", "NONE", "UNKNOWN", "PENDING"}:
        raise PipelineError("AEP-PIPE-BLOCKER", relative, "blocker issue needs a nonempty observable Unblock condition")
    return relative, match.group("value").strip()


def _blocked_entry_blocker(state: Dict[str, Any], path: str) -> str:
    entries = [event for event in state["events"] if event["to"] == "BLOCKED_HUMAN_AUTHORITY"]
    if not entries:
        raise PipelineError("AEP-PIPE-STATE", path, "no BLOCKED_HUMAN_AUTHORITY entry event is recorded")
    match = re.search(r"linked blocker (?P<blocker>ISSUES/\S+?\.md)", entries[-1]["reason"])
    if match is None:
        raise PipelineError("AEP-PIPE-STATE", path, "the BLOCKED_HUMAN_AUTHORITY entry event records no linked blocker")
    return match.group("blocker")


def _handover_contributors(root: Path, milestone: Milestone, state: Mapping[str, Any]) -> List[str]:
    """Read attributed handovers from the immutable target being reviewed."""
    snapshot = _git(root, ["show", state["target_revision"] + ":" + milestone.issue]).stdout
    heading = "## Activity history"
    section = _strip_fenced_blocks(snapshot).partition("\n" + heading + "\n")[2].split("\n## ", 1)[0]
    prefix = "Implementation handover for attempt {} from ".format(state["attempt"])
    labels = set()
    submission_only = set()
    declaration = "Submission only for attempt {}. No implementation contribution.".format(state["attempt"])
    for line in section.splitlines():
        fields = [part.strip() for part in line.strip("|").split("|", 4)]
        if len(fields) != 5:
            continue
        action = fields[4]
        if action.startswith(prefix) or action == declaration:
            label = fields[1].strip("`")
            if ACTOR_RE.fullmatch(label) is None:
                raise PipelineError("AEP-PIPE-REVIEW", milestone.issue, "handover has an invalid participant label")
            if action == declaration:
                submission_only.add(label)
            else:
                labels.add(label)
    submitter = next(event["actor"] for event in reversed(state["events"]) if event["to"] == "AWAITING_PEER_REVIEW")
    if submitter != state["implementor"] and submitter not in submission_only:
        labels.add(submitter)
    return sorted(labels)


def _find_milestone(context: Context, milestone_id: str) -> Milestone:
    matches = [item for item in context.milestones if item.milestone_id == milestone_id]
    if not matches:
        raise PipelineError("AEP-PIPE-AUTH", "PROJECT_SPEC.md", "milestone {!r} is not authorized".format(milestone_id))
    return matches[0]


def _commit_issue(context: Context, milestone: Milestone, text: str) -> None:
    # Recheck the source bytes immediately before replacement. This detects
    # cooperating writers without claiming a general concurrent-writer lock.
    path = context.root / milestone.issue
    current = _read_bytes(path, milestone.issue)
    if current != context.issue_bytes[milestone.milestone_id]:
        raise PipelineError("AEP-PIPE-CONFLICT", milestone.issue, "owning issue changed during transition")
    authority = _read_bytes(context.root / "PROJECT_SPEC.md", "PROJECT_SPEC.md")
    if authority != context.specification_bytes:
        raise PipelineError("AEP-PIPE-CONFLICT", "PROJECT_SPEC.md", "authority source changed during transition")
    _atomic_write(path, text.encode("utf-8"), replace=True)


def _transition(context: Context, arguments: argparse.Namespace) -> str:
    milestone = _find_milestone(context, arguments.milestone)
    state = json.loads(json.dumps(context.states[milestone.milestone_id]))
    source = state["state"]
    target_state = arguments.to
    if arguments.target is not None and target_state != "AWAITING_PEER_REVIEW":
        raise PipelineError("AEP-PIPE-CLI", "command", "--target is valid only for AWAITING_PEER_REVIEW", 2)
    blocked_resume = source == "BLOCKED_HUMAN_AUTHORITY" and target_state == "IN_PROGRESS"
    if arguments.blocker_issue is not None and target_state != "BLOCKED_HUMAN_AUTHORITY" and not blocked_resume:
        raise PipelineError("AEP-PIPE-CLI", "command", "--blocker-issue is valid only for BLOCKED_HUMAN_AUTHORITY or a resume from it", 2)
    if not _legal_transition(source, target_state):
        raise PipelineError("AEP-PIPE-STATE", milestone.issue, "transition {} -> {} is not permitted".format(source, target_state))
    if not _dependencies_satisfied(context, milestone):
        raise PipelineError("AEP-PIPE-AUTH", milestone.issue, "milestone dependencies are not accepted")
    actor = _require_string(arguments.actor, "command", "actor")
    if ACTOR_RE.fullmatch(actor) is None:
        raise PipelineError("AEP-PIPE-CLI", "command", "actor must be a bounded portable participant label", 2)
    utc = _utc_now()
    reason = "Validated transition {} to {}.".format(source, target_state)
    evidence: Optional[str] = None
    blocker: Optional[Tuple[str, str]] = None
    resolved_blocker: Optional[str] = None

    if target_state == "READY":
        _require_clean(context.root)
        if _selected(context) != milestone.milestone_id:
            raise PipelineError("AEP-PIPE-AUTH", milestone.issue, "milestone is not the next dependency-satisfied contract")
    elif target_state == "IN_PROGRESS":
        _require_clean(context.root)
        if blocked_resume:
            if arguments.blocker_issue is None:
                raise PipelineError("AEP-PIPE-CLI", "command", "--blocker-issue is required when resuming from BLOCKED_HUMAN_AUTHORITY", 2)
            resolved = _human_blocker_resolved(context.root, arguments.blocker_issue)
            recorded = _blocked_entry_blocker(state, milestone.issue)
            if resolved[0] != recorded:
                raise PipelineError("AEP-PIPE-BLOCKER", arguments.blocker_issue, "the named blocker {} does not match the recorded entry blocker {}".format(resolved[0], recorded))
            resolved_blocker = resolved[0]
            reason = "Recorded owner decision in {} satisfies the human-authority blocker; implementation attempt {} resumes.".format(resolved[0], state["attempt"])
        else:
            state["attempt"] += 1
            state["implementor"] = actor
            state["base_revision"] = _head(context.root)
            state["target_revision"] = None
            reason = "Implementation attempt {} began from immutable base {}.".format(state["attempt"], state["base_revision"])
    elif target_state == "AWAITING_PEER_REVIEW":
        if arguments.target is None:
            raise PipelineError("AEP-PIPE-CLI", "command", "--target is required for AWAITING_PEER_REVIEW", 2)
        _require_clean(context.root, include_ignored=True)
        target = _target_revision(context.root, arguments.target)
        scope_exclusions = _verify_target_scope(context, milestone, state, target)
        _structural_gate(context.root)
        checks, commands_passed = _run_checks(context.root, milestone)
        postconditions, repository_passed = _repository_postconditions(context, milestone, target)
        passed = commands_passed and repository_passed
        evidence = _write_verification_evidence(
            context, milestone, state, target, actor, checks, postconditions, passed, utc,
            scope_exclusions=scope_exclusions,
        )
        if not passed:
            failed_postconditions = [item["id"] for item in postconditions if item["result"] == "FAIL"]
            reason_parts = []
            if not commands_passed:
                reason_parts.append("accepted verification command failed")
            if failed_postconditions:
                reason_parts.append("repository postconditions failed: {}".format(", ".join(failed_postconditions)))
            raise PipelineError("AEP-PIPE-VERIFY", evidence, "{}; state did not advance".format("; ".join(reason_parts)))
        state["target_revision"] = target
        state["verification_evidence"].append(evidence)
        reason = "Immutable target {} passed structural and accepted deterministic checks; evidence {}.".format(target, evidence)
    elif target_state in {"CHANGES_REQUIRED", "ACCEPTED"}:
        _require_clean(context.root)
        review = _parse_latest_review(context.issue_texts[milestone.milestone_id], milestone.issue)
        contributors = _handover_contributors(context.root, milestone, state)
        if review.reviewer in contributors or (target_state == "ACCEPTED" and actor in contributors):
            raise PipelineError("AEP-PIPE-REVIEW", milestone.issue, "handover implementer cannot review or accept the target")
        if review.reviewer == state["implementor"]:
            raise PipelineError("AEP-PIPE-REVIEW", milestone.issue, "reviewer label equals implementor label")
        if review.target != state["target_revision"]:
            raise PipelineError("AEP-PIPE-REVIEW", milestone.issue, "latest review target does not match verified target")
        reference = "{}#{}".format(milestone.issue, review.reference_fragment)
        if reference not in state["review_references"]:
            state["review_references"].append(reference)
        if target_state == "CHANGES_REQUIRED":
            if review.disposition != "CHANGES_REQUIRED" or review.material_findings < 1:
                raise PipelineError("AEP-PIPE-REVIEW", milestone.issue, "CHANGES_REQUIRED needs that exact disposition and at least one open material finding")
            reason = "Independent review {} recorded {} open material finding(s); within-scope fixes are required.".format(reference, review.material_findings)
        else:
            if review.disposition != "APPROVED" or review.material_findings != 0:
                raise PipelineError("AEP-PIPE-REVIEW", milestone.issue, "ACCEPTED requires disposition APPROVED and zero open material findings")
            _closure_complete(context.issue_texts[milestone.milestone_id], milestone.issue)
            _post_target_drift(context, milestone, state["target_revision"])
            _structural_gate(context.root)
            reason = "Independent review {} approved the verified target with zero open material findings.".format(reference)
    elif target_state == "BLOCKED_HUMAN_AUTHORITY":
        _require_clean(context.root)
        if arguments.blocker_issue is None:
            raise PipelineError("AEP-PIPE-CLI", "command", "--blocker-issue is required for BLOCKED_HUMAN_AUTHORITY", 2)
        blocker = _human_blocker(context.root, arguments.blocker_issue)
        reason = "Human authority is required; linked blocker {} defines the unblock condition.".format(blocker[0])

    _append_event(state, source, target_state, actor, utc, reason)
    updated = _updated_issue_text(
        context, milestone, state, source, target_state, actor, utc, reason,
        evidence=evidence, blocker=blocker, resolved_blocker=resolved_blocker,
    )
    _commit_issue(context, milestone, updated)
    return "PASS {} {} -> {} issue={}\n".format(milestone.milestone_id, source, target_state, milestone.issue)


def _build_parser() -> argparse.ArgumentParser:
    parser = StableArgumentParser(description="Validate and record gates for milestones already authorized by PROJECT_SPEC.md.")
    parser.add_argument("--root", dest="global_root", default=None, help="repository root (default: parent of this script)")
    subparsers = parser.add_subparsers(dest="command", required=True, parser_class=StableArgumentParser)

    status = subparsers.add_parser("status", help="show deterministic authorized milestone state")
    status.add_argument("--root", default=None, help="repository root")
    status.add_argument("--json", action="store_true", help="emit canonical JSON")

    transition = subparsers.add_parser("transition", help="validate and record one lifecycle transition")
    transition.add_argument("--root", default=None, help="repository root")
    transition.add_argument("--milestone", required=True, help="authorized milestone ID")
    transition.add_argument("--actor", required=True, help="attributable participant label (not authenticated)")
    transition.add_argument("--to", required=True, choices=sorted(STATES), help="destination state")
    transition.add_argument("--target", default=None, help="full immutable Git target for review submission")
    transition.add_argument("--blocker-issue", default=None, help="linked BLOCKED/HUMAN issue for human escalation")
    return parser


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = _build_parser()
    arguments = parser.parse_args(argv)
    root_argument = arguments.root if getattr(arguments, "root", None) is not None else arguments.global_root
    root = Path(root_argument) if root_argument is not None else Path(__file__).resolve().parent.parent
    try:
        context = _load_context(root)
        if arguments.command == "status":
            payload = _status_payload(context)
            if arguments.json:
                print(json.dumps(payload, ensure_ascii=False, sort_keys=True, separators=(",", ":")))
            else:
                print("PASS authorized milestone status (milestones={} selected={})".format(
                    len(context.milestones), payload["selected_milestone"] or "NONE"
                ))
                for item in payload["milestones"]:
                    print("{} order={} state={} dependencies={}{}".format(
                        item["id"], item["order"], item["state"],
                        "SATISFIED" if item["dependencies_satisfied"] else "WAITING",
                        " selected" if item["selected"] else "",
                    ))
            return 0
        sys.stdout.write(_transition(context, arguments))
        return 0
    except PipelineError as error:
        print(error.render(), file=sys.stderr)
        print("SUMMARY advanced=0 errors=1", file=sys.stderr)
        return error.exit_code
    except Exception as error:  # Defensive boundary: do not expose an unstable traceback as API.
        print("ERROR AEP-PIPE-INTERNAL command: {}: {}".format(type(error).__name__, error), file=sys.stderr)
        print("SUMMARY advanced=0 errors=1", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
