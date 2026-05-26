from flask import Flask, render_template
from config import Config
from models import db
from routes.stock_routes import stock_bp

import pandas as pd
import joblib

app = Flask(__name__)

# Load ML model
model = joblib.load("models/linear_regression.pkl")

scaler = joblib.load("models/scaler.pkl")

# Load configuration
app.config.from_object(Config)

# Initialize database
db.init_app(app)

# Create tables
with app.app_context():
    db.create_all()

# Register routes
app.register_blueprint(stock_bp)

# Prediction Route
@app.route('/predict')
def predict():

    df = pd.read_csv("data/TSLA.csv")

    df['Close'] = pd.to_numeric(df['Close'], errors='coerce')

    df['Prev_Close'] = df['Close'].shift(1)

    df['Pct_Change'] = df['Close'].pct_change()

    df['Rolling_Mean_5'] = df['Close'].rolling(5).mean()

    df.dropna(inplace=True)

    latest = df.tail(1)

    features = latest[[
        'Prev_Close',
        'Pct_Change',
        'Rolling_Mean_5'
    ]]

    scaled = scaler.transform(features)

    prediction = model.predict(scaled)

    return render_template(
        'prediction.html',
        prediction=round(prediction[0], 2)
    )

if __name__ == "__main__":
    app.run(debug=True)