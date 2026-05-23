# 💹 FinBOT — Financial Analysis Chatbot

> Natural-language financial analysis chatbot | Python · Flask · SEC EDGAR Data

[![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)](https://python.org)
[![Flask](https://img.shields.io/badge/Flask-000000?style=flat-square&logo=flask&logoColor=white)](https://flask.palletsprojects.com)
[![Tests](https://img.shields.io/badge/Tests-15%2F15%20Passing-brightgreen?style=flat-square)](./test_chatbot.py)

---

## 🌟 Overview

**FinBOT** answers natural-language questions about **Microsoft, Tesla, and Apple** using data manually extracted from their official SEC EDGAR 10-K annual filings (FY2022–FY2024).

Ask it anything: *"What is Apple's net profit margin?"* · *"Which company performed best in 2023?"* · *"Compare Tesla and Microsoft revenue"*

Available as a **Bloomberg Terminal-inspired web app** or a lightweight **CLI tool**.

---

## ✨ Features

- 💬 **Natural Language Queries** — keyword-based routing, no ML required
- 📊 **10+ Query Categories** — revenue, net income, assets, liabilities, cash flow, margins, debt ratios
- 📅 **Multi-Year Data** — FY2022, FY2023, FY2024 for all three companies
- 🆚 **Company Comparisons** — side-by-side analysis and best performer detection
- 🖥️ **Dual Mode** — Flask web app (Bloomberg UI) or terminal CLI
- ✅ **15-Case Test Suite** — all tests passing

---

## 📊 Supported Companies & Data

| Company | Ticker | Fiscal Year | Data Source |
|---------|--------|-------------|-------------|
| Microsoft | MSFT | June 30 | SEC EDGAR 10-K |
| Tesla | TSLA | December 31 | SEC EDGAR 10-K |
| Apple | AAPL | Last Sat. of Sept | SEC EDGAR 10-K |

**Metrics covered:** Total Revenue · Net Income · Total Assets · Total Liabilities · Operating Cash Flow · Net Profit Margin · Debt Ratio

---

## 🚀 Getting Started

```bash
# Install dependencies
pip install flask

# Option A — Web App (Bloomberg Terminal UI)
python app.py
# Open http://127.0.0.1:5000

# Option B — Command Line
python cli_chatbot.py

# Option C — Import directly
from chatbot_logic import simple_chatbot
response = simple_chatbot("What is Apple's total revenue?")
```

---

## 💬 Example Queries

```
"What is Apple's revenue?"              → Revenue table for all years
"Tesla net income 2023"                 → Tesla NI for FY2023
"Which company is best?"                → Best performer analysis
"Compare all companies"                 → Side-by-side comparison table
"Apple debt ratio"                      → Debt ratio calculation
"How has net income changed?"           → YoY change analysis
"Microsoft operating cash flow 2024"    → Specific metric lookup
```

---

## 🏗️ Architecture

```
User Query
    │
    ▼
chatbot_logic.py  ← keyword router
    │  1. Detect company (microsoft/msft/tesla/tsla/apple/aapl)
    │  2. Detect year (regex: 20\d{2})
    │  3. Route to topic handler
    ▼
financial_data.py ← SEC 10-K figures (hardcoded)
    │
    ▼
Formatted response
    │
    ├── Web:  Flask (app.py) → JSON → Bloomberg UI
    └── CLI:  cli_chatbot.py → terminal output
```

---

## 📁 File Structure

```
finbot-chatbot/
├── app.py              # Flask server
├── cli_chatbot.py      # Terminal interface
├── chatbot_logic.py    # Core keyword router + response builders
├── financial_data.py   # Raw 10-K data + helper functions
├── test_chatbot.py     # 15-case automated test suite
├── requirements.txt    # Dependencies (flask only)
└── templates/
    └── index.html      # Bloomberg Terminal-inspired UI
```

---

## ✅ Test Results

```bash
python test_chatbot.py
# 15/15 tests passing ✓
```

Covers: single-company queries · all-company tables · year-filtered queries · YoY change · ratio calculations · comparisons · help/greetings · unknown input fallback

---

## 🔮 Future Enhancements

- [ ] Live data via SEC EDGAR API or Alpha Vantage
- [ ] Replace keyword matching with LLM/BERT NLU
- [ ] Interactive charts (Chart.js / Plotly)
- [ ] Expand to any publicly traded company
- [ ] Conversation memory for follow-up questions
