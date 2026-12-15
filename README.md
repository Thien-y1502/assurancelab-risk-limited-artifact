# Risk-Limited Continuous Cyber Assurance Under Selective Omission and Contamination

**Public Reproducibility Code, Benchmark Data, and Publication Figure Artifact (`v1.0.0`)**

Reproducibility code, frozen synthetic benchmark summaries, public Loghub/NSL-KDD MNAR telemetry validation with McNemar & multi-mu sweeps, and V2 vector figures.

## Quick CPU Start (scikit-learn / NumPy / SciPy — No PyTorch Required)

To execute live pathwise e-process verification (`exact_envelope` vs `shifted_aocca` vs `n01` under targeted MNAR high-loss omission), audit all 7,644 archived Loghub/NSL-KDD window metrics and frozen Docker targeted-MNAR summaries (`n=500`), and compute `scikit-learn` confusion/coverage/ROC-AUC/Brier calibration metrics completely offline on CPU (no PyTorch, Docker Engine, or network downloads required):

```bash
pip install -r requirements_cpu.txt
python run_sklearn_repro.py
```

Verified summary JSON and diagnostic figures are saved to `outputs_cpu/`.

## Repository Structure

- `experiments/` — Executable simulation, statistical analysis, and verification scripts along with exact CSV/JSON result tables.
- `reproducibility/` — Archived baseline verification scripts and preserved benchmark data records (when applicable).
- `figures_studio/` — Standalone LaTeX/TikZ (`.tikz.tex`) and Python/Matplotlib (`script.py`, `q1_figure_kit.py`) figure generators with traceable `plot_data.csv`, `provenance.json`, PDF, SVG, and 600 DPI PNG outputs.
- `requirements.txt` — Python dependencies required to execute reproducibility and plotting scripts.
- `SHA256SUMS.txt` — Cryptographic integrity manifest for all archived files.
- `CITATION.cff` & `.zenodo.json` — Structured citation and Zenodo archival metadata.

## License & Scope

Released under the [MIT License](LICENSE). This repository contains strictly the standalone academic code, benchmark data, and figure-generation pipelines required to reproduce the published manuscript results.
