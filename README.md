# Leakage-aware environmental machine learning

Research code accompanying **Leakage-Aware Validation of Explainable Machine Learning for Desertification Proxy Assessment and Environmental Forecasting in Saudi Arabia**.

This repository contains the eight revised experimental notebooks for the Saudi Arabian city-month remote-sensing study (1995–2025). It evaluates model dependence on an operational threshold-derived proxy, geographic generalization, missing-data reconstruction, city-year environmental-indicator forecasting and model explanations. It does **not** provide independently labelled desertification data or establish causal drivers.

## Repository contents

| Notebook | Experiment |
|---|---|
| 01 | Dataset audit and characterization |
| 02 | Algebraic proxy reconstruction and hierarchical leakage diagnosis |
| 03 | Repeated stratified cross-validation, geographic holdouts and location-free feature configurations |
| 04 | Proxy-threshold sensitivity |
| 05 | Chronological one-, two- and three-year environmental-indicator forecasting |
| 06 | Single-variable missing-data reconstruction and downstream sensitivity |
| 07 | Quantitative proxy-aligned explainability |
| 08 | Joint environmental-row missingness, multi-seed forecasts and paired bootstrap comparisons |

The notebook source cells are unchanged from the archived revision notebooks. Saved execution outputs and session-specific notebook metadata were removed for distribution. All analysis settings remain in the code. Notebook 08 extends the experiments in Notebooks 05 and 06 and does not replace the primary complete-case classification experiment.

## Data access and integrity

The source inputs are 13 processed regional CSV files covering 13 Saudi administrative regions, 52 city identifiers and 15,384 city-month records. There are 12,109 complete environmental records in the audited cohort. The exact filenames, row counts and SHA-256 checksums are in [data/input_manifest.csv](data/input_manifest.csv).

This code package intentionally does not include the processed CSVs, row-level predictions, exact row memberships, or the complete internal experimental archives. Access to the original processed CSVs is required for numerical replication. Please contact the authors regarding data access and redistribution permissions. The notebooks begin at the processed-data stage; original scene-level acquisition, sensor harmonization and physical thermal units are not independently verified by this repository.

Once authorized data have been obtained, put all 13 unchanged files in the `data/` directory. Verify the hashes before running any experiment:

```bash
python verify_inputs.py data
```

Do not resave CSVs in Excel or change their line endings: that changes the byte-level hashes. Filenames and hashes in the manifest were checked against the eight result archives.

## Execution in Google Colab (recommended)

1. Open each notebook from the `notebooks/` directory in Google Colab, either through Colab's GitHub importer or by uploading the downloaded `.ipynb` file.
2. Use a Python CPU runtime. Install missing packages as required. Notebooks 03 and 07 contain dependency checks; Notebook 08 checks PyTorch and XGBoost. A general package list is provided in `requirements.txt`.
3. For Notebooks 01 and 02, upload the 13 exact-name CSV files manually in Colab's Files panel into `/content`. Their input-path setting uses `/mnt/data` if present, otherwise `/content`; point it explicitly to the directory containing the verified files if required.
4. For Notebooks 03–08, run the upload cell and select all 13 original regional CSVs when prompted. Use a fresh runtime or remove earlier uploads if duplicate filenames cause ambiguity.
5. Run the notebooks in numeric order. Each notebook reads the original regional CSVs, not the reconstructed values or classifier outputs of an earlier notebook.
6. In Notebook 08, keep the default `FULL` profile for the manuscript experiments. Optionally provide the archived `audit05_results.zip` together with the CSVs to check the exact sequence index and forecast split counts against Notebook 05. The notebook also has hard-coded checks against the expected counts and hashes. `SMOKE` is solely a reduced execution check.
7. Save or download each generated audit output archive to a private working directory. Outputs may contain observation-level information and should not be publicly shared without authorization.

Full classification, reconstruction, recurrent-model and bootstrap experiments may take substantial time. A completed run is not a substitute for independent external-label validation.

## Execution in a local Python/Jupyter environment

Create an environment suited to the recorded package versions or to the compatible packages available on your system:

```bash
python -m venv .venv
```

Activate the virtual environment (Windows PowerShell: `.venv\Scripts\Activate.ps1`; macOS/Linux: `source .venv/bin/activate`). Then run:

```bash
python -m pip install -r requirements.txt
python verify_inputs.py data
python -m jupyterlab
```

The notebooks retain their original path handling, including Colab-specific paths. In their first setup cell, point `DATA` (Notebooks 01–05 and 07) or `ROOT` (Notebook 06) to the absolute path of the verified data directory. For Notebook 08, set the `AUDIT08_DATA_DIR` environment variable before running its first cell. For example, in a new cell at the top of that notebook:

```python
import os
os.environ["AUDIT08_DATA_DIR"] = r"/absolute/path/to/desertification-proxy-xai/data"
os.environ["AUDIT08_PROFILE"] = "FULL"
```

Path edits are deployment configuration only; leave scientific settings, split rules, masks, models and random seeds unchanged. For independent reruns, use a distinct output directory or archive the prior outputs before rerunning.

## Recorded environment and configuration

Notebook 08 FULL run:
- Python 3.13.18
- NumPy 2.4.6
- pandas 2.2.3
- scikit-learn 1.6.1
- Matplotlib 3.10.0
- PyTorch 2.14.1+cpu
- XGBoost 3.4.1
- SciPy 1.16.3

See the original [environment record](reproducibility/audit08_environment.json) and [configuration](reproducibility/audit08_configuration.json). The recorded versions in `requirements-audit08.txt` are not a resolved environment lockfile; the availability and compatibility of platform-specific wheels may vary. PyTorch's CPU build is recorded separately. Earlier notebooks ran in other recorded environments where available, including scikit-learn 1.8.0 in Notebook 02 and scikit-learn 1.6.1 / imbalanced-learn 0.14.2 in Notebook 03; these are not claimed to constitute a single common environment. Exact replication may depend on the installed libraries, hardware and other runtime details.

The `reproducibility/` directory also includes the archived configuration for Notebook 02, the available environment records for Notebooks 01–03, and the Notebook 08 output checksum manifest. The output manifest describes artifacts produced by the original FULL run, not files included in this public code package. The registered masks, fold indices, predictions and metrics can be regenerated using the notebooks when the authorized input data are available.

## Interpretation boundaries

High classification scores measure agreement with the operational proxy, not agreement with independent ecological truth. Removing direct proxy-defining indices alone cannot rule out algebraic or indirect target dependency. Geographic holdouts are not external-label validation. Reconstruction is evaluated using controlled masking of stored observed values. Retrospective reconstruction may use later visible observations and is not used as preprocessing for the primary chronological forecasting experiment. Forecasting and explanation results remain conditional on the archived processed data.

## Citation and version

Use the paper's final bibliographic citation, once available, together with the repository URL and the exact release tag or commit used. Do not treat this repository as an independent land-degradation reference dataset.

Code reuse and licensing should follow the terms declared by the authors in the repository. No data redistribution license is implied.
