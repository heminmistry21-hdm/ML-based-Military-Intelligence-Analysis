# Historical Security Incident Analysis Dashboard

A multipage [Streamlit](https://streamlit.io/) dashboard for exploring historical
incident data with maps, country summaries, filtering, simple trend forecasts, and
an experimental attack-type classifier.

The repository runs immediately with a small **synthetic** dataset. The original raw
GTD CSV and the 1+ GB pickle from the source archive are intentionally excluded so the
project can be cloned and pushed normally, and so restricted third-party data is not
redistributed.

> [!WARNING]
> This is an educational historical-analysis project. Its forecasts, classifications,
> and model outputs are not validated for operational, safety-critical, legal, or
> policy decisions.

## Features

- Overview metrics and historical trends
- Interactive global incident map
- Country-level charts, incident tables, and CSV exports
- Experimental random-forest attack-type classification
- Transparent impact thresholds instead of a misleading model trained directly on
  the values used to define its label
- Linear trend forecasts with explicit limitations
- Filterable data explorer and generated summary report
- Environment-based paths, tests, linting, Docker support, and GitHub Actions CI

## Quick start

Python 3.10–3.12 is recommended.

```bash
python -m venv .venv
```

Activate the environment:

```powershell
# Windows PowerShell
.venv\Scripts\Activate.ps1
```

```bash
# macOS/Linux
source .venv/bin/activate
```

Install and run:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
streamlit run app.py
```

Open <http://localhost:8501>. Without additional configuration, the app clearly
labels itself as running in demo mode.

## Use the full GTD dataset

The GTD provider requires users to accept its terms and says raw data must not be
redistributed. Download the dataset yourself from the official
[GTD download page](https://www.start.umd.edu/gtd-download), review its license, and
place the CSV at:

```text
data/globalterrorismdb.csv
```

The CSV must contain the columns listed in `military_intelligence/data.py`. If the
download uses a different filename, either rename it or set an absolute path:

```powershell
$env:GTD_DATA_PATH = "C:\path\to\globalterrorismdb.csv"
streamlit run app.py
```

```bash
export GTD_DATA_PATH=/path/to/globalterrorismdb.csv
streamlit run app.py
```

The raw dataset is ignored by Git. Keep the provider's required citation and usage
terms with any published analysis.

## Train a model

The prediction page creates a bounded in-memory preview model when no saved model is
available. To create a compressed local model bundle explicitly:

```bash
python scripts/train_attack_model.py
```

Useful options:

```bash
python scripts/train_attack_model.py --max-rows 50000 --estimators 100 --max-depth 18
python scripts/train_attack_model.py --data /path/to/data.csv --output /path/to/model.joblib
```

Generated model files are ignored by Git. This avoids GitHub's file-size limits and
binary compatibility/security problems. Set `ATTACK_MODEL_PATH` to load a trusted
bundle from another location. Never load an untrusted joblib or pickle file.

## Project structure

```text
.
├── .github/workflows/ci.yml       # lint and test workflow
├── .streamlit/config.toml         # Streamlit defaults
├── data/                          # synthetic sample; full GTD data is ignored
├── military_intelligence/         # shared paths, loading, modeling, and rules
├── models/                        # generated model bundles (ignored)
├── pages/                         # Streamlit pages
├── scripts/                       # reproducible data/model utilities
├── tests/                         # automated tests
├── app.py                         # Streamlit entry point
├── Dockerfile
└── requirements.txt
```

## Tests and linting

```bash
pip install -r requirements-dev.txt
ruff check .
pytest
```

The GitHub Actions workflow runs both commands on pushes and pull requests.

## Docker

```bash
docker build -t incident-analysis-dashboard .
docker run --rm -p 8501:8501 incident-analysis-dashboard
```

The image includes the synthetic sample only. Mount or copy a properly licensed full
dataset and configure `GTD_DATA_PATH` when deploying privately.

## Publish to GitHub

Review the files, choose a license appropriate for your code, then run:

```bash
git init
git add .
git commit -m "Initial GitHub-ready release"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
git push -u origin main
```

No software license has been selected automatically; choosing one is an owner/legal
decision. The GTD data has separate terms and is not covered by a code license.

## Known limitations

- The included data is synthetic and demonstrates UI behavior only.
- Linear regression is a baseline trend projection, not a causal forecast.
- Holdout accuracy is not sufficient evidence for operational validity; class
  imbalance, temporal leakage, geography, and calibration require deeper evaluation.
- Historical source data may contain missing values, reporting bias, definitional
  constraints, and sensitive content.

