# MahaCrimeLens

**Open-source descriptive crime-data analytics for Maharashtra, India.**

MahaCrimeLens is an early-stage educational project for cleaning, exploring, and visualising aggregated crime statistics. It is designed to help students, researchers, and developers work with responsibly sourced public data.

> **Project status:** Initial prototype. The included dataset is synthetic and demonstrates the workflow only. It is not official Maharashtra crime data and must not be used to make claims about real districts or communities.

## Features
- Load and validate aggregated crime-count CSV files.
- Summarise cases by year, district, and crime category.
- Explore data through an interactive Streamlit dashboard.
- Export filtered data as CSV.
- Keep provenance, limitations, and responsible-use boundaries explicit.

## Responsible use
This is a descriptive learning tool, not a law-enforcement decision system. Do not use it to identify, profile, or target individuals or communities. Recorded cases are not equivalent to actual crime prevalence. Avoid personal data and precise incident locations. This project intentionally excludes predictive policing and individual risk scoring.

## Quick start
Requires Python 3.10+.

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

The dashboard starts with `data/sample/crime_data_synthetic.csv`.

## CSV schema
Required columns: `year` (integer), `district` (string), `crime_category` (string), `cases` (non-negative integer). Each year/district/category combination must be unique.

## CLI
```bash
pip install -e .
python -m mahacrimelens.cli validate data/sample/crime_data_synthetic.csv
python -m mahacrimelens.cli summary data/sample/crime_data_synthetic.csv
pytest
```

## Roadmap
- [x] CSV schema and validation
- [x] Synthetic demo dataset
- [x] Descriptive summaries and dashboard
- [ ] Add a documented, verified public dataset
- [ ] Add source-specific data-cleaning adapters
- [ ] Add reproducible methodology and data dictionaries

## Data provenance
The sample file is synthetic, not sourced from government records. Before adding real data, document publisher, source URL, licence, retrieval date, coverage, definitions, and limitations in `data/README.md`.

## Disclaimer
Not affiliated with the Government of Maharashtra, Maharashtra Police, or any law-enforcement agency. Not official statistics, forecasts, or operational recommendations.
