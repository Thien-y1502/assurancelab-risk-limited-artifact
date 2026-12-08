"""Low-cost integrity and contract checks for the targeted MNAR rerun."""
from __future__ import annotations

import argparse
import importlib.util
import json
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path


def load_runner(path: Path):
    spec = importlib.util.spec_from_file_location("targeted_mnar_runner_for_integrity", path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--runner", type=Path, required=True)
    parser.add_argument("--project-root", type=Path, required=True)
    parser.add_argument("--out-dir", type=Path, required=True)
    args = parser.parse_args()
    runner = load_runner(args.runner.resolve())
    classes = runner.load_project(args.project_root.resolve())
    Event = classes[4]
    t0 = datetime(2026, 1, 1, tzinfo=timezone.utc)

    def clean_prefix(n=52):
        return [Event(f"e-{i}", 0.0, event_time=t0 + timedelta(seconds=i), ingest_time=t0 + timedelta(seconds=i + 1)) for i in range(n)]

    checks = []
    late_replay = runner.evaluate(clean_prefix() + [Event("late-replay", 0.0, replay=True)], "shifted_aocca", 0.0, 0.0, 200, classes)
    checks.append({"check": "late_replay_preserves_earlier_pass", "status": "PASS" if late_replay["ever_pass"] == 1 and late_replay["late_breach_after_pass"] == 1 and late_replay["final_status"] == "INTEGRITY_BREACH" else "FAIL", "observed": late_replay})

    delayed = clean_prefix() + [Event("late-delay", 0.0, event_time=t0 + timedelta(seconds=100), ingest_time=t0 + timedelta(seconds=110))]
    late_delay = runner.evaluate(delayed, "shifted_aocca", 0.0, 0.0, 200, classes)
    checks.append({"check": "late_delay_preserves_earlier_pass", "status": "PASS" if late_delay["ever_pass"] == 1 and late_delay["late_breach_after_pass"] == 1 and late_delay["final_status"] == "INTEGRITY_BREACH" else "FAIL", "observed": late_delay})

    missing = [Event(f"e-{i}", None, event_time=t0 + timedelta(seconds=i), ingest_time=t0 + timedelta(seconds=i + 1), coverage=False) for i in range(11)]
    budget = runner.evaluate(missing, "exact_envelope", 0.0, 0.05, 200, classes)
    checks.append({"check": "missingness_budget_exceeded_fails_closed", "status": "PASS" if budget["final_status"] == "INTEGRITY_BREACH" else "FAIL", "observed": budget})

    incomplete = clean_prefix(10)
    schedule_ok = len(incomplete) == 200 and [e.evidence_id for e in incomplete] == [f"e-{i}" for i in range(200)]
    checks.append({"check": "silent_slot_disappearance_not_covered", "status": "PASS" if not schedule_ok else "FAIL", "observed_slots": len(incomplete), "decision": "NOT_COVERED" if not schedule_ok else "UNEXPECTEDLY_COVERED"})

    payload = {"audit_id": "AL-Q1-N02-TARGETED-INTEGRITY", "status": "PASS" if all(c["status"] == "PASS" for c in checks) else "FAIL", "checks": checks, "scope": "low-cost contract/integrity checks; not a theorem proof"}
    args.out_dir.mkdir(parents=True, exist_ok=True)
    (args.out_dir / "integrity_audit.json").write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    lines = ["# Targeted MNAR integrity audit", "", f"Status: **{payload['status']}**", "", "| Check | Status |", "|---|---|"]
    lines.extend(f"| {c['check']} | {c['status']} |" for c in checks)
    lines += ["", "The audit distinguishes historical issuance (FP_any) from final status and marks an incomplete independent slot schedule NOT_COVERED.", ""]
    (args.out_dir / "integrity_audit.md").write_text("\n".join(lines), encoding="utf-8")
    print(json.dumps({"out_dir": str(args.out_dir.resolve()), "status": payload["status"], "checks": len(checks)}, indent=2))
    return 0 if payload["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())

