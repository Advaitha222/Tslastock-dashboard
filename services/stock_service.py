import yfinance as yf

def fetch_stock_data():

    symbols = ["TSLA", "AAPL", "MSFT"]

    all_data = []

    for symbol in symbols:

        stock = yf.download(symbol, period="5d")

        for index, row in stock.iterrows():

            daily_return = (
                (row['Close'] - row['Open']) / row['Open']
            ) * 100

            data = {

                "symbol": symbol,

                "date": str(index.date()),

                "open": float(row['Open']),

                "high": float(row['High']),

                "low": float(row['Low']),

                "close": float(row['Close']),

                "volume": int(row['Volume']),

                "daily_return": round(float(daily_return), 2)
            }

            all_data.append(data)

    return all_data