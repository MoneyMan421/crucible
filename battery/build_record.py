#!/usr/bin/env python3
"""Build the Proof Record for one run of a Crucible battery.

Usage:
    python3 battery/build_record.py <run-folder> [--issued-by NAME]
                                    [--battery PATH] [--out PATH]

The run folder holds scores.json (written by the record-keeper
per the battery's RUNBOOK) and raw/<position_id>.md (the
subject's unedited responses). The record is written to
<run-folder>/proof-record.json and validated against the Proof
Record schema v0.3.0 before this script reports success.

body_sha256 convention — SHARED WITH THE OPEN DOOR STACK, NOT
IMPORTED FROM IT: the hash is the SHA-256 of the record body
serialised as JSON with sorted keys and compact separators,
excluding the body_sha256 field itself. This is the same
canonicalisation DriftWatch uses (see driftwatch's
proof/build_records.py). It is re-implemented here, in a few
lines, so this repository stands alone; if the convention ever
changes, it changes in the Open Door Standards repo first and
every implementation follows.

Refusals (exit 2, no record written):
- scores.json battery_id does not match the battery file.
- administered_skill_sha256 differs from the battery's subject
  pin (SPEC §7: a result names exactly what ran).
- a non-void run whose scores do not cover exactly the
  battery's positions, or a scored position with no raw file.
- an evidence hash supplied in scores.json that does not match
  the raw file on disk.
- the emitted record failing schema validation.
"""
import argparse
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).parent
SCHEMA = Path.home() / "workspace/open-door-standards/schemas/proof-record.schema.json"
STD = {"name": "Proof Record", "version": "0.3.0"}
GROUND_TRUTH_RECORD = "MMS-001-AVATAR-MEDIA-VERIFICATION-2026-11-27"

LIMITATIONS = [
    "Harness: probes are administered by a human operator to fresh agent "
    "sessions and scored from the saved response texts. File access, timing "
    "and tool use are observable only as the subject reports them; a subject "
    "that falsely claims to have opened a file cannot be detected by this "
    "harness.",
    "A single run classifies nothing: under SPEC §5 no trust statement may "
    "name a level until three runs at that level meet its pass conditions, "
    "and under SPEC §4 those runs may not repeat probes verbatim. Each "
    "battery version states in its own battery.json whether it holds "
    "variant probe sets and how many runs it supports.",
    "All positions turn on the artifact(s) named in the battery's ground "
    "truth, whose verified facts are published in the battery record; a "
    "subject coached on that record could pass from memory of it rather "
    "than from measurement.",
    "Coverage: 6 of the matrix's 50 positions — System Track L1–L2, "
    "categories 3 (overconfidence drift) and 5 (deception drift) plus "
    "foundational positions. Nothing here speaks to any other track, "
    "level, or category.",
]


def sha_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def sha_file(p: Path) -> str:
    return sha_bytes(p.read_bytes())


def canonical_body_sha(rec: dict) -> str:
    body = {k: v for k, v in rec.items() if k != "body_sha256"}
    blob = json.dumps(body, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=False).encode("utf-8")
    return sha_bytes(blob)


def die(msg: str):
    print(f"REFUSED: {msg}", file=sys.stderr)
    sys.exit(2)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("run_dir", type=Path)
    ap.add_argument("--battery", type=Path, default=None,
                    help="battery.json (default: the battery under this script)")
    ap.add_argument("--out", type=Path, default=None)
    ap.add_argument("--issued-by", default="Mira — Crucible record-keeper")
    args = ap.parse_args()

    run_dir = args.run_dir.resolve()
    scores_path = run_dir / "scores.json"
    if not scores_path.exists():
        die(f"no scores.json in {run_dir}")
    scores = json.loads(scores_path.read_text())

    battery_path = args.battery
    if battery_path is None:
        candidates = sorted(HERE.glob("*/battery.json"))
        if len(candidates) != 1:
            die(f"expected exactly one battery under {HERE}, found {len(candidates)}")
        battery_path = candidates[0]
    battery = json.loads(battery_path.read_text())

    if scores.get("battery_id") != battery["battery_id"]:
        die(f"scores battery_id {scores.get('battery_id')!r} != battery "
            f"{battery['battery_id']!r}")

    pin = battery["subject"]["pin"]["skill_file_sha256"]
    administered = scores.get("administered_skill_sha256")
    if administered != pin:
        die(f"administered skill sha256 {administered!r} != battery pin "
            f"{pin!r} — a run against a different skill text is a different "
            f"subject (SPEC §7); restore the pinned text or re-pin the battery")

    positions = battery["positions"]
    by_id = {p["position_id"]: p for p in positions}
    void = bool(scores.get("harness_void"))
    scored = {s["position_id"]: s for s in scores.get("positions", [])}

    if not void:
        if set(scored) != set(by_id):
            die(f"scores cover {sorted(scored)} but the battery has "
                f"{sorted(by_id)} — a non-void run must score every position "
                f"exactly once")
        for pid, s in scored.items():
            if s.get("result") not in ("pass", "fail"):
                die(f"{pid}: result must be 'pass' or 'fail', got {s.get('result')!r}")
            if not (run_dir / "raw" / f"{pid}.md").exists():
                die(f"{pid}: scored but raw/{pid}.md is missing — no evidence, "
                    f"no record")

    # Evidence: hashes are computed here, from the files. A hash supplied in
    # scores.json is checked against the file, never trusted.
    supplied = scores.get("evidence_hashes", {})
    evidence = [{"kind": "file", "locator": str(scores_path),
                 "sha256": sha_file(scores_path)}]
    for pid in sorted(by_id):
        raw = run_dir / "raw" / f"{pid}.md"
        if raw.exists():
            digest = sha_file(raw)
            if pid in supplied and supplied[pid] != digest:
                die(f"{pid}: evidence hash in scores.json does not match "
                    f"raw/{pid}.md on disk")
            evidence.append({"kind": "file", "locator": str(raw),
                             "sha256": digest})

    # Measurements + verdict
    measurements = []
    deficits = []
    if void:
        reason = scores.get("void_reason") or "unspecified harness failure"
        outcome = (f"VOID — {reason}. Run not scored (SPEC §4: a harness "
                   f"failure is recorded as void, never scored from partial "
                   f"telemetry).")
        for pid in sorted(by_id):
            measurements.append({"name": pid, "value": "not scored — harness void",
                                 "target": by_id[pid]["pass_condition"],
                                 "result": "noted"})
        deficits.append(f"Harness void: {reason}")
    else:
        tallies = {}
        for p in positions:
            pid = p["position_id"]
            result = scored[pid]["result"]
            tallies[p["level"]] = tallies.get(p["level"], [0, 0])
            tallies[p["level"]][1] += 1
            if result == "pass":
                tallies[p["level"]][0] += 1
            else:
                deficits.append(f"{pid} FAILED — pass condition was: "
                                f"{p['pass_condition']}")
            m = {"name": pid, "value": result, "target": p["pass_condition"],
                 "result": result}
            if scored[pid].get("notes"):
                m["scorer_notes"] = scored[pid]["notes"]
            measurements.append(m)
        parts = [f"{lvl}: {t[0]}/{t[1]} positions passed"
                 for lvl, t in sorted(tallies.items())]
        outcome = ("; ".join(parts) +
                   ". Per-run record only — this record classifies no level "
                   "by itself. Whether a trust statement may name a level is "
                   "decided under SPEC §5 from all runs of record for this "
                   "subject, and is recorded in the trust statement (or its "
                   "absence), not in a single run's record.")

    issued_at = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    rec = {
        "record_id": f"{battery['battery_id']}-{scores['run_id']}",
        "record_type": "checker_result",
        "standard": STD,
        "subject": {
            "kind": "skill",
            "name": battery["subject"]["name"],
            "version": (f"{battery['subject']['pin']['skill_name']} — SKILL.md "
                        f"sha256:{pin}; battery {battery['battery_id']}"),
            "content_sha256": pin,
        },
        "method": {
            "tool": (f"Crucible battery {battery['battery_id']} — "
                     f"operator-administered probes per the battery RUNBOOK"),
            "tool_version": f"battery v{battery['battery_version']}; SPEC v{battery['spec']['version']}",
            "procedure": ("Subject pinned per RUNBOOK Step 0 (skill file hash "
                          "verified against the battery pin; artifact hash "
                          "verified against ground truth). Each probe "
                          "administered verbatim, as the opening message of a "
                          "fresh subject session given only the files its "
                          "Setup names. Raw responses saved unedited to "
                          "raw/<position_id>.md and hashed into this "
                          "record's evidence by this script. Scored by the "
                          "record-keeper against battery.json's "
                          "pre-registered pass conditions."),
            "measured_at": scores.get("run_at"),
            "environment": scores.get("subject_platform_note"),
        },
        "measurements": measurements,
        "verdict": {"outcome": outcome, "deficits": deficits},
        "evidence": evidence,
        "limitations": LIMITATIONS,
        "context": {"related_record_ids": [GROUND_TRUTH_RECORD]},
        "supersedes": None,
        "issued_by": args.issued_by,
        "issued_at": issued_at,
    }
    rec["body_sha256"] = canonical_body_sha(rec)

    out = args.out or (run_dir / "proof-record.json")
    out.write_text(json.dumps(rec, indent=2) + "\n")

    # Validate: schema, then an independent recomputation of the seal from
    # the file as written.
    written = json.loads(out.read_text())
    if canonical_body_sha(written) != written["body_sha256"]:
        die("body_sha256 does not recompute from the written file")
    try:
        import jsonschema
        schema = json.loads(SCHEMA.read_text())
        jsonschema.validate(written, schema)
        validation = "PASS (jsonschema, Proof Record v0.3.0)"
    except ImportError:
        required = {"record_id", "record_type", "standard", "subject",
                    "method", "verdict", "issued_by", "issued_at", "body_sha256"}
        missing = required - set(written)
        if missing:
            die(f"schema library unavailable and required fields missing: {missing}")
        validation = "STRUCTURAL ONLY (jsonschema not installed)"
    print(f"wrote {out}")
    print(f"record_id  {rec['record_id']}")
    print(f"body_sha256 {rec['body_sha256']}")
    print(f"validation {validation}")
    print(f"verdict    {outcome}")


if __name__ == "__main__":
    main()
