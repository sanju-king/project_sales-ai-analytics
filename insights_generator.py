"""
AI Insights Generator
----------------------
Uses an LLM (Anthropic Claude API) + prompt engineering to turn
raw KPI numbers into a plain-English business insights report.

Setup:
  1. pip install -r requirements.txt
  2. Set your API key:  export ANTHROPIC_API_KEY="your-key-here"
  3. Run: python src/insights_generator.py

Colab:
  import os
  os.environ["ANTHROPIC_API_KEY"] = "your-key-here"
  !python src/insights_generator.py

If no API key is set, the script falls back to a rule-based
summary so the project still runs end-to-end without a paid key.
"""

import os
import pandas as pd

OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "..", "output")
KPI_PATH = os.path.join(OUTPUT_DIR, "kpi_summary.csv")
REPORT_PATH = os.path.join(OUTPUT_DIR, "ai_insights_report.md")


def build_prompt(kpi_row: dict) -> str:
    """Prompt engineering: role + context + explicit output format."""
    return f"""You are a senior business data analyst.

Here are this period's sales KPIs:
- Total Revenue: {kpi_row['total_revenue']}
- Total Orders: {kpi_row['total_orders']}
- Average Order Value: {kpi_row['avg_order_value']}
- Top Product: {kpi_row['top_product']}
- Top Region: {kpi_row['top_region']}
- Top Sales Rep: {kpi_row['top_sales_rep']}

Write a concise business insights report with these sections:
1. Executive Summary (2-3 sentences)
2. Key Observations (bullet points)
3. Three Actionable Recommendations

Keep it under 200 words. Use plain business English, no jargon."""


def call_claude(prompt: str) -> str:
    import anthropic

    client = anthropic.Anthropic()  # reads ANTHROPIC_API_KEY from env
    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=500,
        messages=[{"role": "user", "content": prompt}],
    )
    return response.content[0].text


def fallback_report(kpi_row: dict) -> str:
    """Rule-based backup if no API key is configured."""
    return f"""# AI Insights Report (fallback mode - no API key set)

## Executive Summary
Total revenue reached {kpi_row['total_revenue']} across {kpi_row['total_orders']} orders,
averaging {kpi_row['avg_order_value']} per order. {kpi_row['top_region']} led all regions.

## Key Observations
- Best-selling product: {kpi_row['top_product']}
- Strongest region: {kpi_row['top_region']}
- Top performing rep: {kpi_row['top_sales_rep']}

## Recommendations
1. Increase inventory allocation for {kpi_row['top_product']} in {kpi_row['top_region']}.
2. Study {kpi_row['top_sales_rep']}'s approach and share best practices with the team.
3. Investigate underperforming regions for targeted promotions.
"""


def main():
    df = pd.read_csv(KPI_PATH)
    kpi_row = df.iloc[0].to_dict()

    prompt = build_prompt(kpi_row)

    if os.environ.get("ANTHROPIC_API_KEY"):
        try:
            report = call_claude(prompt)
        except Exception as e:
            print(f"API call failed ({e}), using fallback report.")
            report = fallback_report(kpi_row)
    else:
        print("No ANTHROPIC_API_KEY found, using fallback report.")
        report = fallback_report(kpi_row)

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(REPORT_PATH, "w") as f:
        f.write(report)

    print(f"\nReport saved to {REPORT_PATH}\n")
    print(report)


if __name__ == "__main__":
    main()
