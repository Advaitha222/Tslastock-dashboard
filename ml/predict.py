import joblib
import pandas as pd

# Load model and scaler
model = joblib.load("models/linear_regression.pkl")

scaler = joblib.load("models/scaler.pkl")

# Load CSV
df = pd.read_csv("data/TSLA.csv")

# Convert Close column to numeric
df['Close'] = pd.to_numeric(df['Close'], errors='coerce')

# Feature Engineering
df['Prev_Close'] = df['Close'].shift(1)

df['Pct_Change'] = df['Close'].pct_change()

df['Rolling_Mean_5'] = df['Close'].rolling(5).mean()

# Remove null rows
df.dropna(inplace=True)

# Latest row
latest = df.tail(1)

# Features
features = latest[[
    'Prev_Close',
    'Pct_Change',
    'Rolling_Mean_5'
]]

# Scale
features_scaled = scaler.transform(features)

# Predict
prediction = model.predict(features_scaled)

print("Next Day Prediction:", round(prediction[0], 2))