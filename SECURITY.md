# Security

## Reporting

Report suspected vulnerabilities privately to the repository owner instead of
opening a public issue containing exploit details or sensitive data.

## Model and data safety

- Joblib and pickle files can execute code while loading. Only use model bundles
  that you generated yourself or obtained from a trusted source.
- Never commit `.env`, `.streamlit/secrets.toml`, restricted datasets, or personally
  identifying information.
- This project is an educational historical-analysis dashboard. Do not use its
  outputs for operational, safety-critical, targeting, or automated decision-making.

