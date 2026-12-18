
from google.cloud import bigquery
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]

PROJECT_ID = "financial-data-governance"
DATASET_ID = "financial_governance"
TABLE_ID = "automated_transactions"

client = bigquery.Client(project=PROJECT_ID)

table_ref = f"{PROJECT_ID}.{DATASET_ID}.{TABLE_ID}"

file_path = BASE / "data/processed/masked_transactions.csv"

# Configure batch loading
job_config = bigquery.LoadJobConfig(
    source_format=bigquery.SourceFormat.CSV,
    skip_leading_rows=1,
    autodetect=True,
    write_disposition=bigquery.WriteDisposition.WRITE_TRUNCATE
)

# Upload masked transaction data
print("Uploading transactions to BigQuery...")

with open(file_path, "rb") as file:
    job = client.load_table_from_file(
        file,
        table_ref,
        job_config=job_config,
        location="US"
    )

job.result()

# Verify uploaded records
table = client.get_table(table_ref)

print("\n====== BIGQUERY INTEGRATION REPORT ======\n")
print(f"Project: {PROJECT_ID}")
print(f"Dataset: {DATASET_ID}")
print(f"Table: {TABLE_ID}")
print(f"Uploaded Records: {table.num_rows}")
print(f"Number of Columns: {len(table.schema)}")

# Execute automated quality validation
query = f"""
SELECT
    COUNT(*) AS total_records,
    COUNT(DISTINCT transaction_id) AS unique_transactions
FROM `{table_ref}`
"""

for row in client.query(query, location="US").result():
    print(f"Total Records: {row.total_records}")
    print(f"Unique Transactions: {row.unique_transactions}")
    print(
        f"Duplicate Records: "
        f"{row.total_records - row.unique_transactions}"
    )

print("\nBigQuery Integration Completed Successfully!")
