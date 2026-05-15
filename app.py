from flask import Flask
from config import Config
from models import db
from routes.stock_routes import stock_bp

app = Flask(__name__)

# Load configuration
app.config.from_object(Config)

# Initialize database
db.init_app(app)

# Create tables
with app.app_context():
    db.create_all()

# Register routes
app.register_blueprint(stock_bp)

if __name__ == "__main__":
    app.run(debug=True)