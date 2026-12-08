# Reproducibility Archive — `02_J37_Risk_Limited_Cyber`

This Tier-1 frozen-evidence repository preserves unmodified source outputs and figure-generation provenance without any data fabrication or model retraining.

## Frozen Data Sources (`frozen_data/`)
- `n01_host_results.json` & `n01_docker_results.json`: Optional-stopping calibration ($R=2{,}000$ host, $R=500$ seed-matched Docker, $T=1{,}000$, seed base `20261030`/`20271030`).
- `n01_azure_aci_logs.txt`: Archived Azure Container Instances execution logs ($R=500$ seed-matched to Docker/Host N01).
- `n02_archived_host_results.json` & `n02_archived_docker_results.json`: Archived adversarial-observability stress test ($R=2{,}000$ host, $R=500$ seed-matched Docker, $T=200$, seed base `20261031`).
- `n02_targeted_host_summary.json`, `n02_targeted_docker_summary.json`, `n02_targeted_host_trajectory_metrics.csv`, `n02_targeted_docker_trajectory_metrics.csv`: Targeted MNAR evaluation ($R=2{,}000$ host = $140{,}000$ rows, $R=500$ Docker = $35{,}000$ overlapping-trajectory rows, $T=200$).
- `SHA256_MANIFEST.json`: Cryptographic digests for all frozen artifacts.
- `plot_inputs/fig1_plot_data.csv` .. `fig6_plot_data.csv`: Immutable plot-ready input tables referenced by `figures_studio/figX/provenance.json`.

## Regenerating All Six Manuscript Figures (`py -3.12`)
```powershell
for ($i = 1; $i -le 6; $i++) {
  py -3.12 "..\figures_studio\fig$i\script.py"
}
```
Each `figures_studio/figX/` directory passes `audit_figure_release.py --require-visual` with live `<text>` SVG nodes (`svg.fonttype='none'`), embedded PDF fonts (`pdf.fonttype=42`), Okabe-Ito colorblind-safe palette, and `600 DPI` PNG previews.
