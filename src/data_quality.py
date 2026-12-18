
import pandas as pd
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]

df = pd.read_csv(BASE / "data/raw/transactions.csv")

# Define data quality rules

checks = {
    "Missing Customer ID": df["customer_id"].isna(),

    "Duplicate Transaction": df.duplicated(
        subset=["transaction_id"], keep="first"
    ),

    "Invalid Amount": (
        df["amount"].isna() | (df["amount"] <= 0)
    ),

    "Inconsistent Currency": ~df["currency"].isin(["INR"]),

    "Invalid Payment Method": ~df["payment_method"].isin(
        ["Credit Card", "Debit Card", "UPI", "Net Banking"]
    ),

    "Invalid Transaction Date": pd.to_datetime(
        df["transaction_date"],
        format="%Y-%m-%d",
        errors="coerce"
    ).isna()
}

# Evaluate quality checks

issues = pd.DataFrame(checks)

report = pd.DataFrame({
    "Quality Check": issues.columns,
    "Failed Records": issues.sum().values,
    "Passed Records": len(df) - issues.sum().values
})

report["Quality Score (%)"] = (
    report["Passed Records"] / len(df) * 100
).round(2)

# Calculate overall record-level quality

valid_records = (~issues.any(axis=1)).sum()
invalid_records = issues.any(axis=1).sum()

quality_score = valid_records / len(df) * 100

# Save reports

output = BASE / "data/processed"
output.mkdir(parents=True, exist_ok=True)

report.to_csv(output / "quality_report.csv", index=False)

df.join(issues).loc[issues.any(axis=1)].to_csv(
    output / "flagged_transactions.csv", index=False
)

# Display results

print("\n====== DATA QUALITY REPORT ======\n")
print(report.to_string(index=False))

print(f"\nTotal Records: {len(df)}")
print(f"Valid Records: {valid_records}")
print(f"Invalid Records: {invalid_records}")
print(f"Overall Data Quality Score: {quality_score:.2f}%")
print("\nQuality reports saved successfully!")
