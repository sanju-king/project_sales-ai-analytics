# 📊 Sales Data Analytics + AI Insights Generator

An end-to-end data analytics project that combines **Data Science, Python, and Generative AI**
to turn raw sales data into charts, KPIs, and an AI-written business insights report.

Built to demonstrate skills in: Data Analysis (Pandas), Data Visualization (Matplotlib),
Prompt Engineering, and LLM API integration (Claude API).

---

## 🚀 Features
- Synthetic sales dataset (1500 records, 18 months, 4 regions, 8 products)
- KPI computation: total revenue, AOV, top product/region/rep
- Auto-generated charts: revenue by region, monthly trend, revenue by product
- AI-powered insights report using prompt engineering + Claude API
- Fallback rule-based report if no API key is set (fully runnable without cost)
- One-click Google Colab notebook included

---

## 📁 Project Structure
```
project_sales-ai-analytics/
├── sales_data.csv            # Synthetic sales dataset (1,500 rows)
├── analysis.py               # EDA, KPI calculation, chart generation
├── insights_generator.py     # LLM-powered insights report (Claude API)
├── Sales_AI_Analytics.ipynb  # Colab notebook (runs both scripts)
├── output/                   # Charts, KPIs and report (created on run)
├── requirements.txt
└── LICENSE
```

---

## 🛠️ Setup & Run Locally
```bash
git clone https://github.com/sanju-king/project_sales-ai-analytics.git
cd project_sales-ai-analytics
pip install -r requirements.txt

# Step 1: Run analysis
python analysis.py

# Step 2 (optional): Generate AI insights (needs Anthropic API key)
export ANTHROPIC_API_KEY="your-key-here"
python insights_generator.py
```

## ▶️ Run in Google Colab
Click below or open `Sales_AI_Analytics.ipynb` in Colab and run all cells:

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/sanju-king/project_sales-ai-analytics/blob/main/Sales_AI_Analytics.ipynb)

---

## 📈 Output

Running both scripts creates an `output/` folder with:
- `revenue_by_region.png`, `monthly_revenue_trend.png`, `revenue_by_product.png`
- `kpi_summary.csv`: the KPIs passed to the language model
- `ai_insights_report.md`: the insights report (rule-based fallback if no API key is set)

---

## 🧠 Tech Stack
- Python 3.10+
- Pandas, Matplotlib
- Anthropic Claude API (prompt engineering)

---

## 📌 Dataset Description
| Column | Description |
|---|---|
| date | Order date |
| product | Product name |
| category | Electronics / Accessories |
| region | North / South / East / West |
| sales_rep | Sales representative name |
| quantity | Units sold |
| unit_price | Price per unit |
| discount_pct | Discount applied (%) |
| net_revenue | Final revenue after discount |

---

## 👤 Author
**Sanjay Surapureddy**
Malla Reddy College of Engineering
Certifications: Data Science & Analytics (APSSDC), Power BI (Jobaaj), Generative AI (GUVI), Python (Great Learning), Prompt Engineering for ChatGPT (Great Learning)

## 📄 License
MIT
