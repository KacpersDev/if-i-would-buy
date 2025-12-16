import yfinance as yf

STOCK_NAME = input("Enter stock name such as (AAPL - Apple) : ")
STOCK_AMOUNT = float(input("Enter amount of stocks : "))
STOCK_YEAR = input("Enter year when you invested such as (2014-01-01) : ")

ticker = yf.Ticker(STOCK_NAME)

def dividend() -> float:
    dividend = 0
    dividends = ticker.dividends[ticker.dividends.index >= STOCK_YEAR]
    for x in dividends:
        dividend += x * STOCK_AMOUNT
    return round(dividend, 2)

def gains() -> float:
    data = ticker.history(start=STOCK_YEAR, auto_adjust=True)
    open = data["Open"].iloc[0]
    close = data["Close"].iloc[-1]
    return ((close - open) * STOCK_AMOUNT)

if __name__ == "__main__":
    dividend_amount = dividend()
    print("=== FINAL GAINES ===")
    gain_tuple = gains()
    print(f"If you would invest {STOCK_AMOUNT} of {STOCK_NAME} in {STOCK_YEAR} you would gain:")
    print(f"{round(gain_tuple, 2)} USD")
    print(f"{round(dividend_amount, 2)} USD in dividends")