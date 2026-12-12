import json
import yfinance as yf

TICKERS = {
    "IE00B4L5Y983": "EUNL.DE", "IE00BMC38736": "VVSM.DE", "IE000J80JTL1": "GRDU.L",
    "IE000YYE6WK5": "DFEN.DE", "LU0290358497": "XEON.DE", "BTC": "BTC-EUR", "ETH": "ETH-EUR",
}

def history(ticker):
    return yf.Ticker(ticker).history(period="3y", auto_adjust=True).dropna(subset=["Close"])

fx = {d.date(): c for d, c in history("EURUSD=X")["Close"].items()}
out = {}
for key, ticker in TICKERS.items():
    rows, rate = [], None
    for date, r in history(ticker).iterrows():
        div = 1
        if ticker == "GRDU.L":  # noteert in USD, omrekenen naar EUR
            rate = fx.get(date.date(), rate)
            if not rate:
                continue
            div = rate
        rows.append({"time": str(date.date()), **{k.lower(): round(float(r[k]) / div, 4) for k in ("Open", "High", "Low", "Close")}})
    print(ticker, len(rows), rows[-1] if rows else "GEEN DATA")
    out[key] = rows

with open("data.json", "w") as f:
    json.dump(out, f)
