from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Stock(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    symbol = db.Column(db.String(10), nullable=False)

    date = db.Column(db.String(20))

    open = db.Column(db.Float)

    high = db.Column(db.Float)

    low = db.Column(db.Float)

    close = db.Column(db.Float)

    volume = db.Column(db.BigInteger)

    daily_return = db.Column(db.Float)

    def __repr__(self):

        return f"{self.symbol}"