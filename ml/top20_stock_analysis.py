import pandas as pd
import yfinance as yf

from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import mean_absolute_error

from statsmodels.tsa.statespace.sarimax import SARIMAX

results = []

stocks = [
    "NVDA","GOOGL","GOOG","AAPL","MSFT",
    "AMZN","TSM","AVGO","TSLA","META",
    "BRK-A","BRK-B","MU","LLY","WMT",
    "JPM","AMD","ASML","XOM","INTC"
]

for ticker in stocks:

    try:

        print(f"\nProcessing {ticker}")

        df = yf.download(
            ticker,
            start="2020-01-01",
            progress=False
        )

        if len(df) < 100:
            continue

        df['Prev_Close'] = df['Close'].shift(1)
        df['Rolling_Mean_5'] = df['Close'].rolling(5).mean()
        df['Target'] = df['Close'].shift(-1)

        df.dropna(inplace=True)

        X = df[['Prev_Close', 'Rolling_Mean_5']]
        y = df['Target']

        split = int(len(df) * 0.8)

        X_train = X[:split]
        X_test = X[split:]

        y_train = y[:split]
        y_test = y[split:]

        scaler = StandardScaler()

        X_train_scaled = scaler.fit_transform(X_train)
        X_test_scaled = scaler.transform(X_test)

        # Linear Regression
        lr = LinearRegression()
        lr.fit(X_train_scaled, y_train)

        lr_pred = lr.predict(X_test_scaled)

        lr_mae = mean_absolute_error(y_test, lr_pred)

        # Random Forest
        rf = RandomForestRegressor(
            n_estimators=100,
            random_state=42
        )

        rf.fit(X_train_scaled, y_train)

        rf_pred = rf.predict(X_test_scaled)

        rf_mae = mean_absolute_error(y_test, rf_pred)

        # SARIMAX
        sarimax = SARIMAX(
            y_train,
            exog=X_train,
            order=(1,1,1)
        )

        sarimax_fit = sarimax.fit(disp=False)

        sarimax_pred = sarimax_fit.forecast(
            steps=len(y_test),
            exog=X_test
        )

        sarimax_mae = mean_absolute_error(
            y_test,
            sarimax_pred
        )

        best_model = min(
            {
                "Linear Regression": lr_mae,
                "Random Forest": rf_mae,
                "SARIMAX": sarimax_mae
            },
            key=lambda x: {
                "Linear Regression": lr_mae,
                "Random Forest": rf_mae,
                "SARIMAX": sarimax_mae
            }[x]
        )

        results.append([
            ticker,
            round(lr_mae,2),
            round(rf_mae,2),
            round(sarimax_mae,2),
            best_model
        ])

    except Exception as e:

        print(f"{ticker} failed:", e)

results_df = pd.DataFrame(
    results,
    columns=[
        "Stock",
        "Linear_MAE",
        "RF_MAE",
        "SARIMAX_MAE",
        "Best_Model"
    ]
)

print(results_df)

results_df.to_csv(
    "top20_model_results.csv",
    index=False
)

print(
    "\nResults saved to top20_model_results.csv"
)