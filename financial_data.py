"""
financial_data.py
-----------------
Manually extracted figures from SEC EDGAR 10-K filings for
Microsoft (MSFT), Tesla (TSLA), and Apple (AAPL).

All monetary values are in USD millions ($M).
Fiscal year ends: MSFT = June 30 | TSLA = Dec 31 | AAPL = late Sept
"""

DATA = {
    "Microsoft": {
        "FY2022": {
            "revenue":        198_270,
            "net_income":      72_738,
            "total_assets":   364_840,
            "total_liabilities": 198_298,
            "operating_cf":    89_035,
        },
        "FY2023": {
            "revenue":        211_915,
            "net_income":      72_361,
            "total_assets":   411_976,
            "total_liabilities": 205_753,
            "operating_cf":    87_582,
        },
        "FY2024": {
            "revenue":        245_122,
            "net_income":      88_136,
            "total_assets":   512_163,
            "total_liabilities": 243_686,
            "operating_cf":   118_548,
        },
    },
    "Tesla": {
        "FY2022": {
            "revenue":         81_462,
            "net_income":      12_556,
            "total_assets":    82_338,
            "total_liabilities": 36_440,
            "operating_cf":    14_724,
        },
        "FY2023": {
            "revenue":         96_773,
            "net_income":      14_999,
            "total_assets":   106_618,
            "total_liabilities": 43_009,
            "operating_cf":    13_256,
        },
        "FY2024": {
            "revenue":         97_690,
            "net_income":       7_092,
            "total_assets":   122_650,
            "total_liabilities": 47_121,
            "operating_cf":    14_225,
        },
    },
    "Apple": {
        "FY2022": {
            "revenue":        394_328,
            "net_income":      99_803,
            "total_assets":   352_755,
            "total_liabilities": 302_083,
            "operating_cf":   122_151,
        },
        "FY2023": {
            "revenue":        383_285,
            "net_income":      96_995,
            "total_assets":   352_583,
            "total_liabilities": 290_437,
            "operating_cf":   113_747,
        },
        "FY2024": {
            "revenue":        391_035,
            "net_income":      93_736,
            "total_assets":   364_980,
            "total_liabilities": 308_030,
            "operating_cf":   118_254,
        },
    },
}

COMPANIES   = list(DATA.keys())
FISCAL_YEARS = ["FY2022", "FY2023", "FY2024"]


def fmt(value: int) -> str:
    """Format a dollar-million value into a readable string."""
    if value >= 1_000_000:
        return f"${value / 1_000_000:.2f} trillion"
    if value >= 1_000:
        return f"${value / 1_000:.1f}B"
    return f"${value}M"


def pct_change(old: int, new: int) -> str:
    change = (new - old) / abs(old) * 100
    direction = "increased" if change > 0 else "decreased"
    return direction, abs(change)


def latest_year(company: str) -> str:
    return FISCAL_YEARS[-1]


def get(company: str, year: str, metric: str) -> int:
    return DATA[company][year][metric]
