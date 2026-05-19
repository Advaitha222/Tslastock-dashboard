from flask import Blueprint, jsonify, render_template, request, redirect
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


# ADD STOCK
@stock_bp.route('/add-stock', methods=['POST'])
def add_stock():

    symbol = request.form['symbol']

    open_price = float(request.form['open'])

    close_price = float(request.form['close'])

    daily_return = (
        (close_price - open_price) / open_price
    ) * 100

    stock = Stock(

        symbol=symbol,

        open=open_price,

        close=close_price,

        daily_return=round(daily_return, 2)
    )

    db.session.add(stock)

    db.session.commit()

    return redirect('/')


# UPDATE STOCK
@stock_bp.route('/update/<int:id>')
def update_stock(id):

    stock = Stock.query.get(id)

    if stock:

        stock.close = stock.close + 10

        stock.daily_return = round(
            ((stock.close - stock.open) / stock.open) * 100,
            2
        )

        db.session.commit()

    return redirect('/')


# DELETE STOCK
@stock_bp.route('/delete/<int:id>')
def delete_stock(id):

    stock = Stock.query.get(id)

    if stock:

        db.session.delete(stock)

        db.session.commit()

    return redirect('/')