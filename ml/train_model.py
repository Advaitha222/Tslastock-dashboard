import yfinance as yf
import pandas as pd
import joblib

from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import mean_absolute_error, r2_score

# Download Tesla data
df = yf.download("TSLA", start="2020-01-01")

# Save CSV
df.to_csv("data/TSLA.csv")

# Feature Engineering
df['Prev_Close'] = df['Close'].shift(1)

df['Pct_Change'] = df['Close'].pct_change()

df['Rolling_Mean_5'] = df['Close'].rolling(5).mean()

# Target column
df['Target'] = df['Close'].shift(-1)

df.dropna(inplace=True)

# Features
features = [
    'Prev_Close',
    'Pct_Change',
    'Rolling_Mean_5'
]

X = df[features]

y = df['Target']

# Train/Test split
split = int(len(df) * 0.8)

X_train = X[:split]
X_test = X[split:]

y_train = y[:split]
y_test = y[split:]

# Scaling
scaler = StandardScaler()

X_train = scaler.fit_transform(X_train)

X_test = scaler.transform(X_test)

# Models
lr = LinearRegression()

rf = RandomForestRegressor()

# Train
lr.fit(X_train, y_train)

rf.fit(X_train, y_train)

# Predict
lr_pred = lr.predict(X_test)

rf_pred = rf.predict(X_test)

# Evaluation
print("\nLinear Regression")

print("MAE:", mean_absolute_error(y_test, lr_pred))

print("R2 Score:", r2_score(y_test, lr_pred))

print("\nRandom Forest")

print("MAE:", mean_absolute_error(y_test, rf_pred))

print("R2 Score:", r2_score(y_test, rf_pred))

# Save models
joblib.dump(lr, "models/linear_regression.pkl")

joblib.dump(rf, "models/random_forest.pkl")

joblib.dump(scaler, "models/scaler.pkl")

print("\nModels saved successfully.")