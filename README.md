
# Financial Transaction Data Governance & Quality System

An end-to-end financial data governance system designed to automate
data quality validation, ETL processing, metadata management,
data lineage, privacy protection, and cloud data warehousing.

## Key Features

- Automated data quality monitoring across six validation rules
- Financial transaction cleaning and standardization
- ETL pipeline with invalid record quarantine
- Metadata catalog and data classification
- Dataset-level data lineage tracking
- HMAC-SHA256-based identifier pseudonymization
- Automated Google Cloud BigQuery integration
- Interactive Streamlit governance dashboard

## Project Results

| Performance Metric | Result |
|---|---:|
| Synthetic transactions processed | 10,200 |
| Automated validation rules | 6 |
| Initially flagged records | 836 |
| Recovered records | 96 |
| Quarantined records | 740 |
| Raw data pass rate | 91.80% |
| Post-ETL pass rate | 92.75% |
| Validated BigQuery records | 9,460 |
| Duplicate IDs after ingestion | 0 |
| Metadata attributes cataloged | 9 |

## Technology Stack

- Python, Pandas, NumPy
- SQL, Google Cloud Platform, BigQuery
- Streamlit, Plotly
- Faker, HMAC-SHA256
- Git and GitHub

## Architecture

Raw Data → Quality Validation → ETL Processing →
Metadata and Lineage → Privacy Protection →
BigQuery Data Warehouse → Governance Reporting

## Installation

    pip install -r requirements.txt

## Execution

Run the scripts in the following order:

    python src/generate_data.py
    python src/data_quality.py
    python src/etl_pipeline.py
    python src/metadata.py

Set a MASKING_KEY environment variable before running:

    python src/data_masking.py

Configure Google Cloud Application Default Credentials and
create a BigQuery dataset to enable optional cloud ingestion.

    python src/bigquery_integration.py

Launch the dashboard:

    python -m streamlit run app.py

## Limitations

This portfolio project uses synthetic financial data.
Metadata ownership and classification policies are illustrative.
The dashboard uses local processed data, while cloud ingestion
is handled by a separate Python integration script.

## Author

Keshav Khandelwal
Computer Science and Engineering
JECRC University, Jaipur
