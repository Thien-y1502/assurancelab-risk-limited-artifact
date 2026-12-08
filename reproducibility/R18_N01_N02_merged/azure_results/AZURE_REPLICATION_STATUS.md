# Azure independent replication status

Status: `PASS` for the bounded iid container reproduction.

- Subscription: Azure for Students (ID recorded in `account_context.json`)
- Region: Southeast Asia
- Temporary resource group: `rg-assurancelab-q1n01-20261030`
- Temporary ACR image digest: `sha256:808beac2f64deceaca7946eb75d4564f9cc0a6f432a4d37008758b96adf20040`
- Container state: `Succeeded`
- Replicates: 500 per scenario
- Horizon: 1,000
- Seed: 20261030
- Output: `aci_logs.txt` and `aci_state.json`

The Azure run reproduced the exact observed counts from the local Docker run:
the proposed e-process had 10 unsafe-boundary false-PASS events (2.0%), the
repeated pointwise normal baseline had 213 (42.6%), fixed-horizon normal had 25
(5.0%), and likelihood-ratio had 16 (3.2%). This is independent cross-host
container evidence, not enterprise deployment validation.

After the logs were saved, the temporary resource group was deleted.
`cleanup_check.txt` records the final `false` existence check. No pre-existing
resource group was modified.
