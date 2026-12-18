
import pandas as pd
import numpy as np
from faker import Faker
from pathlib import Path

fake = Faker("en_IN")
Faker.seed(42)
rng = np.random.default_rng(42)

n = 10000

df = pd.DataFrame({
    "transaction_id": [f"TXN{i:06d}" for i in range(1, n+1)],
    "customer_id": rng.integers(1000, 5000, n),
    "transaction_date": [
        fake.date_between(start_date="-1y", end_date="today")
        for _ in range(n)
    ],
    "amount": np.round(rng.uniform(100, 100000, n), 2),
    "currency": ["INR"] * n,
    "merchant_category": rng.choice(
        ["Retail", "Grocery", "Travel", "Healthcare", "Electronics"], n
    ),
    "payment_method": rng.choice(
        ["Credit Card", "Debit Card", "UPI", "Net Banking"], n
    ),
    "transaction_status": rng.choice(
        ["Success", "Failed", "Pending"], n, p=[0.85, 0.10, 0.05]
    ),
    "location": rng.choice(
        ["Jaipur", "Delhi", "Mumbai", "Bengaluru", "Pune"], n
    )
})

# Introduce intentional data quality issues

df["customer_id"] = df["customer_id"].astype("Int64")
df.loc[rng.choice(n, 200, replace=False), "customer_id"] = pd.NA

df.loc[rng.choice(n, 150, replace=False), "amount"] = -500

df.loc[rng.choice(n, 100, replace=False), "currency"] = "inr"

df.loc[rng.choice(n, 100, replace=False), "payment_method"] = "Unknown"

df["transaction_date"] = df["transaction_date"].astype(str)
df.loc[rng.choice(n, 100, replace=False), "transaction_date"] = "invalid_date"

# Introduce duplicate records
df = pd.concat(
    [df, df.sample(200, random_state=42)],
    ignore_index=True
)

# Save dataset
output = Path(__file__).resolve().parents[1] / "data/raw/transactions.csv"
output.parent.mkdir(parents=True, exist_ok=True)

df.to_csv(output, index=False)

print(f"Dataset generated: {len(df)} records")
print(f"Saved to: {output}")
print(df.head())
