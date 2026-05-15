from flask import Blueprint, jsonify, render_template
from models import db, Stock
from services.stock_service import fetch_stock_data

stock_bp = Blueprint('stock_bp', __name__)


# HOME PAGE
@stock_bp.route('/')
def home():

    stocks = Stock.query.all()

    return render_template(
        "index.html",
        stocks=stocks
    )


# FETCH STOCK DATA
@stock_bp.route('/fetch-stocks')
def fetch_stocks():

    stock_data = fetch_stock_data()

    for data in stock_data:

        stock = Stock(

            symbol=data['symbol'],

            date=data['date'],

            open=data['open'],

            high=data['high'],

            low=data['low'],

            close=data['close'],

            volume=data['volume'],

            daily_return=data['daily_return']
        )

        db.session.add(stock)

    db.session.commit()

    return jsonify({
        "message": "Stock data stored successfully"
    })


# GET ALL STOCKS
@stock_bp.route('/stocks')
def get_stocks():

    stocks = Stock.query.all()

    result = []

    for stock in stocks:

        result.append({

            "id": stock.id,

            "symbol": stock.symbol,

            "date": stock.date,

            "open": stock.open,

            "close": stock.close,

            "daily_return": stock.daily_return
        })

    return jsonify(result)


# DELETE STOCK
@stock_bp.route('/delete/<int:id>')
def delete_stock(id):

    stock = Stock.query.get(id)

    if stock:

        db.session.delete(stock)

        db.session.commit()

        return jsonify({
            "message": "Deleted Successfully"
        })

    return jsonify({
        "message": "Stock Not Found"
    })