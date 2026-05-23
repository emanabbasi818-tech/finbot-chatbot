"""
chatbot_logic.py
----------------
Keyword-based query router that maps natural-language financial questions
to structured answers derived from 10-K extracted data.

Supported query categories (with aliases):
  1. total revenue
  2. net income / earnings
  3. net income change / earnings growth
  4. total assets
  5. total liabilities / debt
  6. operating cash flow
  7. net profit margin
  8. debt ratio / leverage
  9. best performing company
  10. compare companies
  11. help / what can you do
"""

import re
from financial_data import DATA, FISCAL_YEARS, COMPANIES, fmt, pct_change, get

# ── Helpers ────────────────────────────────────────────────────────────────

def _detect_company(text: str):
    """Return matched company name or None."""
    t = text.lower()
    mapping = {
        "microsoft": "Microsoft", "msft": "Microsoft",
        "tesla":     "Tesla",     "tsla": "Tesla",
        "apple":     "Apple",     "aapl": "Apple",
    }
    for key, name in mapping.items():
        if key in t:
            return name
    return None


def _detect_year(text: str):
    """Return e.g. 'FY2024' if found, else latest year."""
    match = re.search(r"(20\d{2})", text)
    if match:
        candidate = f"FY{match.group(1)}"
        if candidate in FISCAL_YEARS:
            return candidate
    return FISCAL_YEARS[-1]   # default to latest


def _build_table(metric: str, label: str) -> str:
    """Build a plain-text table of metric across all companies & years."""
    lines = [f"\n{'Company':<12}" + "".join(f"{y:>10}" for y in FISCAL_YEARS)]
    lines.append("─" * (12 + 10 * len(FISCAL_YEARS)))
    for co in COMPANIES:
        row = f"{co:<12}"
        for yr in FISCAL_YEARS:
            row += f"{fmt(get(co, yr, metric)):>10}"
        lines.append(row)
    return "\n".join(lines)


# ── Response builders ──────────────────────────────────────────────────────

def _revenue(text: str) -> str:
    company = _detect_company(text)
    year    = _detect_year(text)
    if company:
        val = get(company, year, "revenue")
        return (f"📈 {company}'s total revenue for {year} was **{fmt(val)}**.\n\n"
                f"Source: {company} 10-K filing, SEC EDGAR.")
    # No specific company — show full table
    return ("📊 **Total Revenue — All Companies (USD)**\n"
            + _build_table("revenue", "Revenue")
            + "\n\n_Source: SEC EDGAR 10-K filings (FY2022–FY2024)_")


def _net_income(text: str) -> str:
    company = _detect_company(text)
    year    = _detect_year(text)
    if company:
        val = get(company, year, "net_income")
        return (f"💰 {company}'s net income for {year} was **{fmt(val)}**.\n\n"
                f"Source: {company} 10-K filing, SEC EDGAR.")
    return ("💰 **Net Income — All Companies (USD)**\n"
            + _build_table("net_income", "Net Income")
            + "\n\n_Source: SEC EDGAR 10-K filings (FY2022–FY2024)_")


def _net_income_change(text: str) -> str:
    company = _detect_company(text)
    targets = [company] if company else COMPANIES
    lines = []
    for co in targets:
        old_yr, new_yr = FISCAL_YEARS[-2], FISCAL_YEARS[-1]
        old = get(co, old_yr, "net_income")
        new = get(co, new_yr, "net_income")
        direction, pct = pct_change(old, new)
        delta = abs(new - old)
        lines.append(
            f"• **{co}**: Net income {direction} by **{fmt(delta)}** "
            f"({pct:.1f}%) from {old_yr} ({fmt(old)}) to {new_yr} ({fmt(new)})."
        )
    header = "📉📈 **Net Income Year-over-Year Change (FY2023 → FY2024)**\n\n"
    return header + "\n".join(lines) + "\n\n_Source: SEC EDGAR 10-K filings_"


def _assets(text: str) -> str:
    company = _detect_company(text)
    year    = _detect_year(text)
    if company:
        val = get(company, year, "total_assets")
        liab = get(company, year, "total_liabilities")
        equity = val - liab
        return (f"🏦 {company} {year} balance sheet:\n\n"
                f"- **Total Assets:** {fmt(val)}\n"
                f"- **Total Liabilities:** {fmt(liab)}\n"
                f"- **Shareholders' Equity:** {fmt(equity)}\n\n"
                f"_Source: {company} 10-K, SEC EDGAR_")
    return ("🏦 **Total Assets — All Companies (USD)**\n"
            + _build_table("total_assets", "Total Assets")
            + "\n\n_Source: SEC EDGAR 10-K filings (FY2022–FY2024)_")


def _liabilities(text: str) -> str:
    company = _detect_company(text)
    year    = _detect_year(text)
    if company:
        val  = get(company, year, "total_liabilities")
        ast  = get(company, year, "total_assets")
        ratio = val / ast * 100
        return (f"⚖️ {company}'s total liabilities for {year}: **{fmt(val)}**\n\n"
                f"- Debt Ratio: **{ratio:.1f}%** of total assets\n\n"
                f"_Source: {company} 10-K, SEC EDGAR_")
    return ("⚖️ **Total Liabilities — All Companies (USD)**\n"
            + _build_table("total_liabilities", "Total Liabilities")
            + "\n\n_Source: SEC EDGAR 10-K filings (FY2022–FY2024)_")


def _operating_cf(text: str) -> str:
    company = _detect_company(text)
    year    = _detect_year(text)
    if company:
        val = get(company, year, "operating_cf")
        rev = get(company, year, "revenue")
        margin = val / rev * 100
        return (f"💵 {company}'s operating cash flow for {year}: **{fmt(val)}**\n\n"
                f"- Op CF Margin: **{margin:.1f}%** of revenue\n\n"
                f"_Source: {company} 10-K, SEC EDGAR_")
    return ("💵 **Operating Cash Flow — All Companies (USD)**\n"
            + _build_table("operating_cf", "Op Cash Flow")
            + "\n\n_Source: SEC EDGAR 10-K filings (FY2022–FY2024)_")


def _margin(text: str) -> str:
    company = _detect_company(text)
    year    = _detect_year(text)
    targets = [company] if company else COMPANIES
    lines = []
    for co in targets:
        for yr in ([year] if company else FISCAL_YEARS):
            rev = get(co, yr, "revenue")
            ni  = get(co, yr, "net_income")
            m   = ni / rev * 100
            lines.append(f"• **{co} {yr}**: Net margin = **{m:.1f}%**")
    return "📊 **Net Profit Margin**\n\n" + "\n".join(lines) + "\n\n_Formula: Net Income ÷ Revenue_"


def _debt_ratio(text: str) -> str:
    company = _detect_company(text)
    year    = _detect_year(text)
    targets = [company] if company else COMPANIES
    lines = []
    for co in targets:
        for yr in ([year] if company else FISCAL_YEARS):
            liab = get(co, yr, "total_liabilities")
            ast  = get(co, yr, "total_assets")
            r    = liab / ast * 100
            risk = "🔴 High" if r > 80 else ("🟡 Moderate" if r > 50 else "🟢 Low")
            lines.append(f"• **{co} {yr}**: Debt ratio = **{r:.1f}%** — {risk}")
    return "⚖️ **Debt Ratio (Total Liabilities ÷ Total Assets)**\n\n" + "\n".join(lines)


def _best_performer(text: str) -> str:
    yr = FISCAL_YEARS[-1]
    scores = {}
    for co in COMPANIES:
        rev = get(co, yr, "revenue")
        ni  = get(co, yr, "net_income")
        margin = ni / rev * 100
        scores[co] = margin
    best = max(scores, key=scores.get)
    lines = [f"• {co}: {v:.1f}% net margin" for co, v in sorted(scores.items(), key=lambda x: -x[1])]
    return (f"🏆 **Best Performer by Net Profit Margin ({yr})**\n\n"
            + "\n".join(lines)
            + f"\n\n**Winner: {best}** with the highest net margin.")


def _compare(text: str) -> str:
    yr = _detect_year(text)
    rows = []
    for co in COMPANIES:
        rev  = get(co, yr, "revenue")
        ni   = get(co, yr, "net_income")
        ocf  = get(co, yr, "operating_cf")
        liab = get(co, yr, "total_liabilities")
        ast  = get(co, yr, "total_assets")
        rows.append(
            f"**{co}** ({yr})\n"
            f"  Revenue: {fmt(rev)} | Net Income: {fmt(ni)} | "
            f"Net Margin: {ni/rev*100:.1f}% | Debt Ratio: {liab/ast*100:.1f}% | "
            f"Op CF: {fmt(ocf)}"
        )
    return "📊 **Company Comparison**\n\n" + "\n\n".join(rows)


def _help_msg() -> str:
    return (
        "👋 **Welcome to the Financial Analysis Chatbot!**\n\n"
        "I can answer questions about **Microsoft, Tesla, and Apple** "
        "based on their SEC 10-K filings (FY2022–FY2024).\n\n"
        "**Try asking:**\n"
        "- What is Apple's total revenue?\n"
        "- How has Tesla's net income changed?\n"
        "- Show me Microsoft's operating cash flow\n"
        "- What are total assets for all companies?\n"
        "- Compare all companies\n"
        "- Which company has the best net margin?\n"
        "- What is Apple's debt ratio?\n\n"
        "_Tip: You can include a company name and/or year (e.g. 2022, 2023, 2024) in your question._"
    )


# ── Main router ────────────────────────────────────────────────────────────

def simple_chatbot(user_query: str) -> str:
    """
    Route a natural-language financial query to the correct response builder.
    Uses keyword matching — no ML required.
    """
    q = user_query.lower().strip()

    if not q:
        return "Please type a question. Type **help** to see what I can answer."

    # Help (use \b word boundaries to avoid "hi" matching inside "which")
    if any(w in q for w in ["help", "what can you", "what do you", "capabilities"]) \
       or re.search(r'\b(hi|hello)\b', q):
        return _help_msg()

    # Net income change (must come before generic net income check)
    if any(w in q for w in ["change", "growth", "grew", "increase", "decrease", "differ",
                             "year over year", "yoy", "last year", "compare income",
                             "compare earnings"]):
        if any(w in q for w in ["net income", "earnings", "profit", "income"]):
            return _net_income_change(q)

    # Best performer (check before margin to catch "best net margin")
    if any(w in q for w in ["best", "top", "winner", "outperform", "strongest"]):
        return _best_performer(q)

    # Revenue
    if any(w in q for w in ["revenue", "sales", "turnover", "top line"]):
        return _revenue(q)

    # Net income / earnings
    if any(w in q for w in ["net income", "net profit", "earnings", "bottom line"]):
        return _net_income(q)

    # Operating cash flow
    if any(w in q for w in ["cash flow", "operating cf", "cashflow", "cash from operations"]):
        return _operating_cf(q)

    # Assets
    if any(w in q for w in ["asset", "balance sheet"]):
        return _assets(q)

    # Liabilities / debt
    if any(w in q for w in ["liabilit", "debt", "owe", "obligations"]):
        return _liabilities(q)

    # Margin
    if any(w in q for w in ["margin", "profitab", "profit margin", "net margin"]):
        return _margin(q)

    # Debt ratio / leverage
    if any(w in q for w in ["debt ratio", "leverage", "gearing", "solvency"]):
        return _debt_ratio(q)

    # Compare
    if any(w in q for w in ["compare", "versus", " vs ", "side by side", "all companies"]):
        return _compare(q)

    # Fallback
    return (
        "🤔 I'm not sure I understand that query.\n\n"
        "I can help with: **revenue, net income, assets, liabilities, "
        "cash flow, margins, debt ratios, comparisons**.\n\n"
        "Type **help** to see example questions."
    )
