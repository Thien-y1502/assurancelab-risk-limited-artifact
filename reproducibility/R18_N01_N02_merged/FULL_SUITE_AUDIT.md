# Full-suite audit

Command:

```text
py -m pytest -q
```

Observed result on 2026-10-31: the complete repository suite passed after the
source-faithful Huber baseline, serial-composition benchmark, proof audit,
wheel rebuild, and Docker smoke updates. Docker was enabled only for
Docker-dependent checks and stopped afterward.

```text
py -m pytest tests/test_anytime.py -q
5 passed

Full repository result: `all tests passed`.
```

The raw pytest output is stored at `FULL_SUITE_RAW.txt` in this reproducibility bundle and at
`artifacts/al_q1_n02_full_pytest.txt` in the source tree. Stage 323, 330, 331,
and 335 were rerun successfully after Docker Desktop and the local image cache
were made available.
