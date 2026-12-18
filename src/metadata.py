
import pandas as pd
import json
from pathlib import Path
from datetime import datetime, timezone

BASE = Path(__file__).resolve().parents[1]

raw = pd.read_csv(BASE / "data/raw/transactions.csv")
clean = pd.read_csv(BASE / "data/processed/clean_transactions.csv")
rejected = pd.read_csv(
    BASE / "data/processed/rejected_transactions.csv"
)

output = BASE / "data/processed"

descriptions = {
    "transaction_id": "Unique transaction identifier",
    "customer_id": "Identifier associated with a customer",
    "transaction_date": "Date of financial transaction",
    "amount": "Monetary value of transaction",
    "currency": "Transaction currency code",
    "merchant_category": "Business category of merchant",
    "payment_method": "Method used for payment",
    "transaction_status": "Current transaction status",
    "location": "Transaction city"
}

sensitivity = {
    "customer_id": "Confidential",
    "transaction_id": "Restricted",
    "amount": "Confidential",
    "location": "Confidential"
}

# Generate metadata catalog

metadata = []

for column in raw.columns:
    metadata.append({
        "column_name": column,
        "data_type": str(raw[column].dtype),
        "description": descriptions.get(column, ""),
        "classification": sensitivity.get(column, "Internal"),
        "missing_values": int(raw[column].isna().sum()),
        "unique_values": int(raw[column].nunique()),
        "data_owner": "Financial Data Management Team (Demo)",
        "data_steward": "Data Governance Analyst (Demo)"
    })

pd.DataFrame(metadata).to_csv(
    output / "metadata_catalog.csv", index=False
)

# Define data lineage

lineage = {
    "generated_at": datetime.now(timezone.utc).isoformat(),
    "source": "data/raw/transactions.csv",
    "source_records": len(raw),
    "transformations": [
        "Currency standardization",
        "Data type conversion",
        "Data quality validation",
        "Duplicate identification",
        "Record segregation"
    ],
    "destinations": [
        {
            "file": "data/processed/clean_transactions.csv",
            "records": len(clean),
            "status": "Validated"
        },
        {
            "file": "data/processed/rejected_transactions.csv",
            "records": len(rejected),
            "status": "Quarantined"
        }
    ]
}

with open(output / "data_lineage.json", "w") as file:
    json.dump(lineage, file, indent=4)

print("\n====== DATA GOVERNANCE REPORT ======\n")
print(f"Metadata catalog created for {len(metadata)} columns")
print(f"Source Records: {len(raw)}")
print(f"Validated Records: {len(clean)}")
print(f"Quarantined Records: {len(rejected)}")
print("\nData classification completed!")
print("Data lineage generated successfully!")
