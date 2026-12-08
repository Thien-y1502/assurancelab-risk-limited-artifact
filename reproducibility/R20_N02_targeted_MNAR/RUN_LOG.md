# Run log

All commands were run from `<LOCAL_WORKSPACE_REDACTED>`.

## Deterministic smoke

```text
py artifacts/targeted_rerun_input_2026-11-01/targeted_mnar_runner.py --project-root handoff/al_q1_merged_aocc_anytime_2026-10-31 --smoke
SMOKE PASS: counterexample, clean reduction, late replay, finite algebra.
```

## Host campaign

```text
py artifacts/targeted_rerun_input_2026-11-01/targeted_mnar_runner.py --project-root handoff/al_q1_merged_aocc_anytime_2026-10-31 --replicates 2000 --horizon 200 --seed 20261101 --save-traces --out-dir artifacts/targeted_mnar_host_2026-11-01
COMPLETED; trajectory_rows=140000
```

## Integrity audit

```text
py benchmarks/targeted_integrity_audit.py --runner artifacts/targeted_rerun_input_2026-11-01/targeted_mnar_runner.py --project-root handoff/al_q1_merged_aocc_anytime_2026-10-31 --out-dir artifacts/targeted_mnar_integrity_audit_2026-11-01
PASS; checks=4
```

## Docker campaign

The container used `python:3.12-slim`, `--network none`, seed `20261102`,
500 trajectories per scenario/regime, and exited with code 0. Image digest and
runtime metadata are in `docker/DOCKER_RUN_METADATA.json`. Docker was shut down
after completion.

