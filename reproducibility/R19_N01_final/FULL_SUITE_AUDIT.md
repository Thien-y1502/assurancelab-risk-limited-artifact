# Full-suite audit

Command:

```text
py -m pytest -q
```

Observed result on 2026-10-30: the complete repository suite passed. The new
AL-Q1-N01 tests also passed separately:

```text
py -m pytest tests/test_anytime.py -q
5 passed

Full repository result: `all tests passed`.
```

The raw pytest output is stored at `FULL_SUITE_RAW.txt` in this reproducibility bundle and at
`artifacts/al_q1_n01_full_pytest.txt` in the source tree. Stage 323, 330, 331,
and 335 were rerun successfully after Docker Desktop and setuptools were made
available.
