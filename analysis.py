"""
Sales Data Analysis
--------------------
Loads sales_data.csv, computes KPIs, generates charts.
Run: python src/analysis.py
Colab: works out of the box after !git clone, no changes needed.
"""

import pandas as pd
import matplotlib.pyplot as plt
import os

DATA_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "sales_data.csv")
OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "..", "output")
os.makedirs(OUTPUT_DIR, exist_ok=True)


def load_data(path=DATA_PATH):
    df = pd.read_csv(path, parse_dates=["date"])
    return df


def compute_kpis(df):
    kpis = {
        "total_revenue": round(df["net_revenue"].sum(), 2),
        "total_orders": len(df),
        "avg_order_value": round(df["net_revenue"].mean(), 2),
        "top_product": df.groupby("product")["net_revenue"].sum().idxmax(),
        "top_region": df.groupby("region")["net_revenue"].sum().idxmax(),
        "top_sales_rep": df.groupby("sales_rep")["net_revenue"].sum().idxmax(),
    }
    return kpis


def monthly_revenue(df):
    df["month"] = df["date"].dt.to_period("M")
    return df.groupby("month")["net_revenue"].sum()


def plot_charts(df):
    # Revenue by region
    region_rev = df.groupby("region")["net_revenue"].sum().sort_values()
    plt.figure(figsize=(7, 4))
    region_rev.plot(kind="barh", color="#4C72B0")
    plt.title("Revenue by Region")
    plt.xlabel("Net Revenue")
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "revenue_by_region.png"))
    plt.close()

    # Monthly revenue trend
    monthly = monthly_revenue(df)
    plt.figure(figsize=(9, 4))
    monthly.plot(kind="line", marker="o", color="#55A868")
    plt.title("Monthly Revenue Trend")
    plt.ylabel("Net Revenue")
    plt.xlabel("Month")
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "monthly_revenue_trend.png"))
    plt.close()

    # Revenue by product
    product_rev = df.groupby("product")["net_revenue"].sum().sort_values(ascending=False)
    plt.figure(figsize=(8, 4))
    product_rev.plot(kind="bar", color="#C44E52")
    plt.title("Revenue by Product")
    plt.ylabel("Net Revenue")
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "revenue_by_product.png"))
    plt.close()

    print(f"Charts saved to {OUTPUT_DIR}/")


def main():
    df = load_data()
    kpis = compute_kpis(df)

    print("=== SALES KPIs ===")
    for k, v in kpis.items():
        print(f"{k}: {v}")

    plot_charts(df)

    # Save KPI summary to CSV for reuse (e.g. by insights_generator.py)
    pd.DataFrame([kpis]).to_csv(os.path.join(OUTPUT_DIR, "kpi_summary.csv"), index=False)
    print(f"\nKPI summary saved to {OUTPUT_DIR}/kpi_summary.csv")


if __name__ == "__main__":
    main()
