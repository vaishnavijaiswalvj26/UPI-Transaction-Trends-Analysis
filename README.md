# UPI Transaction Trends Analysis

**Period:** April–November 2026  
**Tools:** Python, Pandas, Matplotlib  
**Project type:** Beginner data analysis project

## Overview
This project analyses eight months of UPI activity: banks live on UPI, transaction volume, total transaction value and estimated average transaction value per transaction.

## Questions explored
- How did transaction volume and total value change?
- How did the number of banks live change?
- How did estimated average transaction value change?
- How strongly were transaction volume and total value associated?

## Dataset
`data/upi_monthly_2026.csv`

| Column | Description |
|---|---|
| `month` | Reporting month (YYYY-MM) |
| `banks_live` | Number of banks live on UPI |
| `transaction_volume_mn` | Transaction volume, in millions |
| `transaction_value_inr_cr` | Transaction value, in INR crore |

Derived average transaction value (INR per transaction):

`transaction_value_inr_cr * 10 / transaction_volume_mn`

## Key findings
- Transaction volume increased **10.60%** from April to November.
- Total transaction value increased **7.23%**.
- Banks live increased from **713 to 763** (50 net additions).
- Average transaction value decreased **3.04%** between the first and last observations.
- October had the highest volume and total value.
- April had the highest average transaction value; August had the lowest.
- Pearson correlation between volume and total value: **0.8580**.

Correlation describes association, not causation. Only eight monthly observations are included.

## Project structure
```text
UPI-Transaction-Trends-Analysis/
├── data/upi_monthly_2026.csv
├── charts/
├── reports/UPI_Transaction_Trends_Analysis_Final.pdf
├── UPI_Transaction_Analysis.py
├── README.md
├── requirements.txt
└── upi_monthly_analysis.csv
```

## Learning and Development

This project was completed as an independent learning project. I used AI-assisted, step-by-step guidance while developing the Python code and took the time to understand the purpose of each part, including data cleaning, calculations, statistical analysis and visualisation.

The project helped me develop practical familiarity with Python, Pandas and Matplotlib, and improve my understanding of how financial data can be analysed and interpreted.

## Run locally
1. Install Python 3.
2. Open a terminal in this folder.
3. Install packages: `pip install -r requirements.txt`
4. Run: `python UPI_Transaction_Analysis.py`

The script prints the analysis, refreshes the three chart images and exports `upi_monthly_analysis.csv`.

## Source
National Payments Corporation of India (NPCI), UPI Product Statistics:  
https://www.npci.org.in/product/upi/product-statistics?financialYear=2026-27

NPCI notes that its published UPI statistics exclude transactions where debit and credit are to the same account.

## Limitations
There are only eight observations. The dataset does not include P2P/P2M splits, transaction-size bands, merchant categories or bank-level detail, so possible explanations for changes in average transaction value cannot be tested here.
