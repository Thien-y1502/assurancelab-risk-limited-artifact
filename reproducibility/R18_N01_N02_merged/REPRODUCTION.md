# Reproduction protocol

## Local clean-room command

From the project root:

```text
py -m pip install -e .
py -m pytest tests/test_anytime.py -q
py benchmarks/anytime_false_assurance.py --replicates 2000 --horizon 1000 --seed 20261030 --out-dir artifacts/al_q1_n01_benchmark_final
py benchmarks/plot_anytime_results.py --results artifacts/al_q1_n01_benchmark_final/results.json --out-dir artifacts/al_q1_n01_benchmark_final
```

Expected unit result: `5 passed`. The benchmark writes `results.json`,
`report.md`, `command.txt`, and the PNG/SVG figure.

## Docker command

```text
docker compose -f docker-compose.anytime.yml run --rm anytime-benchmark
```

This exact command was executed successfully on 2026-10-30. The raw log and
container-generated results are in `docker_results/`; the image was built from
the locked wheel.

## Environment

- source tree: `reproducibility/R18_N01_N02_merged/results`
- execution date: `2026-10-30`
- Python launcher used: `py` (Python 3.15 host; Docker recipe targets Python 3.12)
- dependencies: standard library plus the existing package; Matplotlib is only
  needed for the figure script.

## Reproducibility tier

The local run is an R3-style rerun of the scripted source on the same machine,
and the Docker run is a container reproduction with frozen seeds and raw
outputs. An independent Azure ACI run also completed with the same frozen
seed/horizon and matching counts; the temporary resource group was deleted
afterward.
