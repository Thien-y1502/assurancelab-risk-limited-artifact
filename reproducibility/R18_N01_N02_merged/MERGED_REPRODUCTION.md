# Reproduction map for the merged paper

## N01

Use the existing root `REPRODUCTION.md`, `Dockerfile.anytime`, `docker-compose.anytime.yml` and `results/`, `docker_results/`, `azure_results/` directories.

## N02

Host:

```text
py benchmarks/adversarial_observability.py --replicates 2000 --horizon 200 --seed 20261031 --out-dir <output>
```

Docker:

```text
docker compose -f docker-compose.observability.yml up --build --abort-on-container-exit
```

The locked wheel hash in the merged snapshot is:

```text
F7376E74FFD6BA9ADCBDC97AEFE65AE2B851A503EA74D25C26B58E23BAFBE51B
```

The Docker image digest and raw output are under `n02_results/docker_500/`.

