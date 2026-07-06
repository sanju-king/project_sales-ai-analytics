# 📊 Sales Data Analytics + AI Insights Generator

A end-to-end data analytics project that combines **Data Science, Python, and Generative AI**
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
sales-ai-analytics/
├── data/
│   └── sales_data.csv          # Raw dataset
├── src/
│   ├── analysis.py             # EDA, KPIs, chart generation
│   └── insights_generator.py   # AI-powered insights report
├── output/                     # Generated charts + reports (created on run)
├── Sales_AI_Analytics.ipynb    # Google Colab notebook
├── requirements.txt
└── README.md
```

---

## 🛠️ Setup & Run Locally
```bash
git clone https://github.com/YOUR_USERNAME/sales-ai-analytics.git
cd sales-ai-analytics
pip install -r requirements.txt

# Step 1: Run analysis
python src/analysis.py

# Step 2 (optional): Generate AI insights (needs Anthropic API key)
export ANTHROPIC_API_KEY="your-key-here"
python src/insights_generator.py
```

## ▶️ Run in Google Colab
Click below or open `Sales_AI_Analytics.ipynb` in Colab and run all cells:

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/YOUR_USERNAME/sales-ai-analytics/blob/main/Sales_AI_Analytics.ipynb)

---

## 📈 Sample Output
- `output/revenue_by_region.png`
- `output/monthly_revenue_trend.png`
- `output/revenue_by_product.png`
- `output/ai_insights_report.md`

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
