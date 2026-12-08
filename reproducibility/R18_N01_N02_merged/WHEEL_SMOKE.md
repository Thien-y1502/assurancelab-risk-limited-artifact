# Wheel smoke

Built wheel:

```text
assurance_lab-0.1.0a11-py3-none-any.whl
SHA-256: DC197BE5DD1FBF57BAC93A3512439C7593BE2AEC0AAE94C7A3CD4F0A55DD45D6
```

The wheel was installed into a fresh local virtual environment with
`--no-deps` and imported successfully. A one-observation `AnytimeCertificate`
smoke returned `UNKNOWN`, which is the expected abstaining state before a
boundary crossing. The same locked wheel was subsequently installed inside the
Python 3.12 Docker benchmark; that container run is recorded under
`docker_results/`. Independent cross-host replication remains open.
