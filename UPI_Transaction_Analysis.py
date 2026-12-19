from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
DATA_FILE = ROOT / "data" / "upi_monthly_2026.csv"
CHART_DIR = ROOT / "charts"
CHART_DIR.mkdir(exist_ok=True)

df = pd.read_csv(DATA_FILE)
required = {"month", "banks_live", "transaction_volume_mn", "transaction_value_inr_cr"}
missing = required - set(df.columns)
if missing:
    raise ValueError(f"Missing required columns: {sorted(missing)}")
if df[list(required)].isna().any().any():
    raise ValueError("Dataset contains missing values.")
if df["transaction_volume_mn"].le(0).any():
    raise ValueError("Transaction volume must be greater than zero.")

print("UPI TRANSACTION DATASET")
print("=" * 50)
print(f"Rows: {len(df)}")
print(f"Columns: {len(df.columns)}")
print("\nMissing values:")
print(df.isna().sum())
print(f"\nDuplicate rows: {df.duplicated().sum()}")

df["month"] = pd.to_datetime(df["month"], format="%Y-%m")
df = df.sort_values("month").reset_index(drop=True)
df["avg_transaction_value"] = df["transaction_value_inr_cr"] * 10 / df["transaction_volume_mn"]

print("\nSTATISTICAL SUMMARY")
print(df[["banks_live","transaction_volume_mn","transaction_value_inr_cr","avg_transaction_value"]].describe().round(2))

def month_name(row):
    return row["month"].strftime("%B %Y")

for label, col, fn in [
    ("Highest transaction volume","transaction_volume_mn","max"),
    ("Lowest transaction volume","transaction_volume_mn","min"),
    ("Highest transaction value","transaction_value_inr_cr","max"),
    ("Lowest transaction value","transaction_value_inr_cr","min"),
    ("Highest average transaction value","avg_transaction_value","max"),
    ("Lowest average transaction value","avg_transaction_value","min")
]:
    idx = df[col].idxmax() if fn == "max" else df[col].idxmin()
    print(f"{label}: {month_name(df.loc[idx])}")

first, last = df.iloc[0], df.iloc[-1]
growth = lambda a,b: (b/a - 1)*100
print("\nAPRIL-TO-NOVEMBER GROWTH")
print(f"Transaction volume: {growth(first.transaction_volume_mn,last.transaction_volume_mn):.2f}%")
print(f"Total transaction value: {growth(first.transaction_value_inr_cr,last.transaction_value_inr_cr):.2f}%")
print(f"Banks live: {growth(first.banks_live,last.banks_live):.2f}%")
print(f"Average transaction value: {growth(first.avg_transaction_value,last.avg_transaction_value):.2f}%")
print(f"Net banks added: {int(last.banks_live-first.banks_live)}")
print(f"Correlation (volume vs total value): {df.transaction_volume_mn.corr(df.transaction_value_inr_cr):.4f}")
print("Note: Correlation describes association, not causation. There are only eight monthly observations.")

for col,title,ylabel,name in [
    ("transaction_volume_mn","Monthly UPI Transaction Volume","Volume (million)","01_transaction_volume.png"),
    ("transaction_value_inr_cr","Monthly UPI Transaction Value","Value (INR crore)","02_transaction_value.png"),
    ("avg_transaction_value","Monthly Average UPI Transaction Value","Average value per transaction (INR)","03_average_transaction_value.png")
]:
    fig,ax=plt.subplots(figsize=(8.4,4.2))
    ax.plot(df["month"].dt.strftime("%b"),df[col],marker="o",linewidth=2)
    ax.set(title=title,xlabel="Month",ylabel=ylabel)
    ax.grid(True,alpha=.28)
    fig.tight_layout()
    fig.savefig(CHART_DIR/name,dpi=180,bbox_inches="tight")
    plt.close(fig)

export = df.copy()
export["month"] = export["month"].dt.strftime("%Y-%m")
export.to_csv(ROOT/"upi_monthly_analysis.csv",index=False)
print(f"\nCharts saved in: {CHART_DIR}")
print(f"Analysis table saved: {ROOT/'upi_monthly_analysis.csv'}")
