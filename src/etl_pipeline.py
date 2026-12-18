
import pandas as pd
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]

# EXTRACT
df = pd.read_csv(BASE / "data/raw/transactions.csv")
original_count = len(df)

# TRANSFORM
clean = df.copy()

# Standardize currency
clean["currency"] = clean["currency"].str.strip().str.upper()

# Convert dates and amounts
clean["transaction_date"] = pd.to_datetime(
    clean["transaction_date"],
    format="%Y-%m-%d",
    errors="coerce"
)

clean["amount"] = pd.to_numeric(
    clean["amount"], errors="coerce"
)

# Validate transformed records
checks = pd.DataFrame({
    "missing_customer": clean["customer_id"].isna(),

    "duplicate_transaction": clean.duplicated(
        subset=["transaction_id"], keep="first"
    ),

    "invalid_amount": (
        clean["amount"].isna() | (clean["amount"] <= 0)
    ),

    "invalid_currency": ~clean["currency"].isin(["INR"]),

    "invalid_payment": ~clean["payment_method"].isin(
        ["Credit Card", "Debit Card", "UPI", "Net Banking"]
    ),

    "invalid_date": clean["transaction_date"].isna()
})

# Separate valid and rejected records
failed = checks.any(axis=1)

valid = clean.loc[~failed].copy()
rejected = df.join(checks).loc[failed].copy()

# LOAD
output = BASE / "data/processed"
output.mkdir(parents=True, exist_ok=True)

valid.to_csv(output / "clean_transactions.csv", index=False)
rejected.to_csv(output / "rejected_transactions.csv", index=False)

# Report pipeline performance
retention_rate = len(valid) / original_count * 100

print("\n====== ETL PIPELINE REPORT ======\n")

print(f"Extracted Records: {original_count}")
print(f"Accepted Records: {len(valid)}")
print(f"Rejected Records: {len(rejected)}")
flagged = pd.read_csv(output / "flagged_transactions.csv")
baseline_valid = original_count - len(flagged)
print(f"Recovered Records: {len(valid) - baseline_valid}")
print(f"Data Retention Rate: {retention_rate:.2f}%")

print("\nETL Pipeline Completed Successfully!")