import pandas as pd
from statsmodels.tsa.statespace.sarimax import SARIMAX
from sklearn.metrics import mean_absolute_error, mean_squared_error

# Load Tesla data
df = pd.read_csv("data/TSLA.csv")

# Convert Close to numeric
df['Close'] = pd.to_numeric(df['Close'], errors='coerce')

# Feature Engineering
df['Prev_Close'] = df['Close'].shift(1)
df['Rolling_Mean_5'] = df['Close'].rolling(5).mean()

df.dropna(inplace=True)

# Target series
y = df['Close']

# Exogenous variables
X = df[['Prev_Close', 'Rolling_Mean_5']]

# Train/Test Split
split = int(len(df) * 0.8)

y_train = y[:split]
y_test = y[split:]

X_train = X[:split]
X_test = X[split:]

# SARIMAX Model
model = SARIMAX(
    y_train,
    exog=X_train,
    order=(1, 1, 1)
)

model_fit = model.fit()

# Forecast
predictions = model_fit.forecast(
    steps=len(y_test),
    exog=X_test
)

# Evaluation
mae = mean_absolute_error(y_test, predictions)

rmse = mean_squared_error(
    y_test,
    predictions
) ** 0.5

print("\nSARIMAX RESULTS")

print("MAE:", mae)

print("RMSE:", rmse)