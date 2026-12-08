# Docker execution status

The benchmark container definition is present in `Dockerfile.anytime` and
`docker-compose.anytime.yml`. A real container run was attempted on
2026-10-30 with:

```text
docker compose -f docker-compose.anytime.yml run --rm anytime-benchmark
```

The host Docker Desktop Linux engine was not running and the local service
could not be started from this session (`failed to connect to the docker API at
npipe:////./pipe/dockerDesktopLinuxEngine`). Therefore Docker execution is
`NOT_TESTED`; the local Python run is the executed evidence. The handoff does
not label the Docker gate as PASS. Re-run the exact command on a host with the
Docker daemon enabled before making a container-specific claim.
