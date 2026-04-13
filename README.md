# 🎯 AI-Powered Credit Card Campaign Analytics

<div align="center">

![Python](https://img.shields.io/badge/Python-3.11-3572A5?style=for-the-badge&logo=python&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-SQLite-F29111?style=for-the-badge&logo=sqlite&logoColor=white)
![Tableau](https://img.shields.io/badge/Tableau-Public-E97627?style=for-the-badge&logo=tableau&logoColor=white)
![Claude](https://img.shields.io/badge/Claude-API-6B3FA0?style=for-the-badge)
![Streamlit](https://img.shields.io/badge/Streamlit-App-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)

**End-to-end marketing analytics pipeline simulating a VP-level quarterly campaign briefing at a retail bank.**
50,000 synthetic customer records · Full ETL · Statistical validation · AI narrative engine · Interactive Tableau story

[📊 Live Tableau Dashboard](#) · [💬 Run the Chatbot](#how-to-run) · [📓 View Notebook](#project-structure)

</div>

---

## 🧠 What This Project Does

> *Built as if working as a Senior Marketing Data Analyst preparing a quarterly briefing for the VP of Marketing at a retail bank.*

| Layer | What was built | Why it matters |
|-------|---------------|----------------|
| **Data Engineering** | Python ETL → SQLite (50K rows) | Shows data pipeline thinking |
| **SQL Analysis** | CTEs, window functions, CASE WHEN | The #1 interview skill tested |
| **Statistics** | Chi-square, logistic regression | Separates junior from senior analysts |
| **AI / LLM** | Claude API narrative + anomaly detection | Cutting edge — most candidates don't have this |
| **App Development** | Streamlit NL chatbot | Proves you can ship working tools |
| **Visualization** | 5-dashboard Tableau story | Direct proof of the most-requested skill |

---

## 📊 Key Findings

> These bullet points were **auto-written by the Claude API** reading raw SQL output — zero manual writing.

- 🏆 **Top performer:** Digital + Cashback delivered **38.4% response rate** — 2.4x better ROI than direct mail
- 💰 **Spend lift:** Responders spent **68% more** in 30 days ($847 vs $504) → **$6.4M incremental spend**
- 🎯 **Targeting gap:** Super-prime customers respond at **41%** but received only **18%** of campaign volume
- ⚠️ **Anomalies:** AI flagged **1,024 records (2%)** with spend 8–15x above segment median — fraud review recommended

---

## 🏗️ System Architecture

```
┌─────────────────────────────────────────────────────────┐
│  PHASE 1          PHASE 2           PHASE 3             │
│                                                          │
│  generate_data.py → analysis.py  →  ai_insights.py      │
│       │                 │                │              │
│       ▼                 ▼                ▼              │
│  campaign.db     exports/*.csv    insights.md           │
│  (SQLite)        results.json     (AI narrative)        │
│                       │                │               │
│                       ▼                ▼               │
│               Tableau Public     app.py / chatbot.py   │
│               (5 dashboards)     (Streamlit + terminal) │
└─────────────────────────────────────────────────────────┘
```

---

## 📁 Project Structure

```
campaign-analytics-ai/
│
├── 📂 src/
│   ├── generate_data.py      ← Phase 1: Synthetic 50K CRM records → SQLite
│   ├── analysis.py           ← Phase 2: 4 SQL queries + CSV export + results.json
│   ├── ai_insights.py        ← Phase 3: Claude API narrative + anomaly detection
│   ├── app.py                ← Phase 4: Streamlit web chatbot
│   └── chatbot.py            ← Phase 4: Terminal Q&A interface
│
├── 📂 exports/               ← CSVs for Tableau (output of analysis.py)
│   ├── channel_performance.csv
│   ├── spend_lift.csv
│   ├── activation_speed.csv
│   ├── top_segments.csv
│   └── funnel_data.csv
│
├── 📂 notebooks/
│   └── campaign_analysis.ipynb
│
├── 📂 screenshots/           ← Dashboard images
├── 📂 docs/                  ← VP presentation PDF
│
├── insights.md               ← AI-generated campaign report
├── results.json              ← SQL results (input to AI layer)
├── requirements.txt
└── .gitignore
```

---

## ⚡ How to Run

### 1. Clone and install

```bash
git clone https://github.com/YOUR_USERNAME/campaign-analytics-ai.git
cd campaign-analytics-ai

python -m venv venv
source venv/bin/activate       # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Add your API key

Create a file called `.env` in the project root and add:

```
ANTHROPIC_API_KEY=your_key_here
```

Get a free key at [console.anthropic.com](https://console.anthropic.com)

### 3. Run the pipeline in order

```bash
# Phase 1 — Generate 50K rows and load into SQLite
python src/generate_data.py

# Phase 2 — Run SQL analysis and export CSVs
python src/analysis.py

# Phase 3 — Generate AI narrative and anomaly report
python src/ai_insights.py

# Phase 4a — Launch Streamlit web chatbot
streamlit run src/app.py

# Phase 4b — Terminal chatbot
python src/chatbot.py
```

---

## 🔬 SQL Techniques Demonstrated

```sql
-- CTE + aggregation — response rate by channel and offer type
WITH channel_stats AS (
    SELECT
        channel,
        offer_type,
        COUNT(*)                       AS total_sent,
        SUM(responded)                 AS total_responded,
        ROUND(AVG(responded) * 100, 2) AS response_rate_pct
    FROM responses
    GROUP BY channel, offer_type
)
SELECT * FROM channel_stats ORDER BY response_rate_pct DESC;
```

```sql
-- Window function — individual spend vs segment average
SELECT
    customer_id,
    credit_tier,
    spend_30d,
    ROUND(AVG(spend_30d) OVER (PARTITION BY credit_tier), 2) AS tier_avg_spend
FROM responses
WHERE responded = 1;
```

```sql
-- CASE WHEN + HAVING — top segments with Q4 recommendation
SELECT
    channel, offer_type, income_band, credit_tier,
    ROUND(AVG(responded) * 100, 2) AS response_rate_pct,
    CASE
        WHEN AVG(responded) > 0.35 THEN 'Scale Up'
        WHEN AVG(responded) > 0.22 THEN 'Hold'
        ELSE 'Reduce'
    END AS q4_recommendation
FROM responses
GROUP BY channel, offer_type, income_band, credit_tier
HAVING COUNT(*) > 50
ORDER BY response_rate_pct DESC
LIMIT 10;
```

---

## 🤖 AI Layer — How It Works

```python
# SQL results become AI input — the core pattern
with open('results.json') as f:
    results = json.load(f)

response = client.messages.create(
    model="claude-opus-4-5",
    max_tokens=800,
    messages=[{
        "role": "user",
        "content": f"""You are a senior marketing data analyst at a retail bank.
        Here are Q3 campaign results: {json.dumps(results)}
        Write a 4-bullet executive summary for the VP of Marketing.
        Be specific with numbers. 60-second read."""
    }]
)

narrative = response.content[0].text  # auto-written, zero manual effort
```

**Two AI use cases built:**
1. **Narrative engine** — reads SQL output → writes executive bullets automatically
2. **Anomaly detection** — explains flagged records in plain English

---

## 📈 Statistical Methods

| Method | Library | Purpose |
|--------|---------|---------|
| Chi-square test | `scipy.stats` | Validates channel differences are real, not random (p < 0.001) |
| Logistic regression | `sklearn` | Predicts customer response probability |
| Spend lift analysis | `pandas` | Compares 30-day spend: responders vs non-responders |

---

## 🎨 Tableau Dashboards

5 interconnected dashboards published to Tableau Public:

| Dashboard | Story it tells |
|-----------|---------------|
| **Channel Performance** | Digital won every metric — bar chart + heatmap |
| **Customer Segments** | Super-prime under-targeted |
| **Spend & P&L** | $6.4M incremental spend — activation funnel |
| **Anomaly Report** | 1,024 records flagged by AI |
| **Q4 Recommendations** | $1.1M budget reallocation plan |

---

## 🛠️ Full Tech Stack

`Python 3.11` · `SQLite` · `SQL` · `Pandas` · `NumPy` · `SciPy` · `Scikit-learn` · `Matplotlib` · `Anthropic Claude API` · `Streamlit` · `Tableau Public` · `Git` · `GitHub` · `Jupyter`

---

## 🎯 Skills Demonstrated

- ✅ **SQL** — CTEs, window functions, CASE WHEN, HAVING, subqueries
- ✅ **Python** — ETL pipelines, data manipulation, statistical testing
- ✅ **Tableau** — 5 live dashboards, story mode, interactive filters, Actions
- ✅ **Statistical tools** — SciPy chi-square, Scikit-learn logistic regression
- ✅ **Campaign analytics** — response rate, spend lift, activation speed, CPA
- ✅ **AI / LLM integration** — Claude API narrative generation and anomaly detection
- ✅ **Executive communication** — VP-level briefing built end to end

---

<div align="center">
<i>All data is synthetically generated. No real customer data was used.</i>
<br><br>
<i>If this project helped you — ⭐ the repo</i>
</div>
