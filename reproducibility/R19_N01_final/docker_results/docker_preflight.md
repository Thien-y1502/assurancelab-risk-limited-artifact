# Docker execution status

The benchmark container definition is present in `Dockerfile.anytime` and
`docker-compose.anytime.yml`. A real container run was attempted on
2026-10-30 with:

```text
docker compose -f docker-compose.anytime.yml run --rm anytime-benchmark
```

Docker Desktop was started successfully and the exact command completed with
exit code 0. The image was built from the locked wheel and executed the
benchmark inside the container. Image digest:

```text
sha256:371f28e049fb8b64c02f8f2919ac4920a82c67492a6f2dac319f65c0132fd79b
```

The container output is in this directory (`results.json`, `report.md`, and
`command.txt`). Docker execution is now `PASS` for the bounded iid benchmark;
this remains a container reproduction, not an enterprise deployment claim.
