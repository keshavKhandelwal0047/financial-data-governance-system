
import pandas as pd
import hashlib
import hmac
import os
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]

df = pd.read_csv(
    BASE / "data/processed/clean_transactions.csv"
)

secret = os.environ["MASKING_KEY"].encode()

# Generate consistent pseudonymous identifiers
def mask_id(value, prefix):
    token = hmac.new(
        secret,
        f"{prefix}:{value}".encode(),
        hashlib.sha256
    ).hexdigest()[:24]

    return f"{prefix}_{token}"

masked = df.copy()

masked["customer_id"] = masked["customer_id"].apply(
    lambda x: mask_id(int(x), "CUST")
)

masked["transaction_id"] = masked["transaction_id"].apply(
    lambda x: mask_id(x, "TXN")
)

# Replace exact amounts with amount ranges
masked["amount_range"] = pd.cut(
    masked["amount"],
    bins=[0, 1000, 10000, 50000, float("inf")],
    labels=["0-1K", "1K-10K", "10K-50K", "50K+"]
)

# Remove detailed confidential fields
masked = masked.drop(columns=["amount", "location"])

masked.to_csv(
    BASE / "data/processed/masked_transactions.csv",
    index=False
)

print("\n====== DATA PRIVACY REPORT ======\n")
print(f"Records processed: {len(masked)}")
print("Customer IDs: Pseudonymized")
print("Transaction IDs: Pseudonymized")
print("Transaction amounts: Generalized")
print("Location: Removed")
print("\nData masking completed successfully!")
