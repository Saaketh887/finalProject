
# Stock Price Predictor
# Final Project
#
# Downloads the stock's prices from the past year.
# Uses linear regression to make a prediction.
# Creates a line chart showing past prices and future predictions.

import yfinance as yf
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from sklearn.linear_model import LinearRegression


def get_stock_data(ticker):
    # Gets past year of data for this stock
    stock = yf.Ticker(ticker)
    data = stock.history(period="1y")

    # Only gets the closing price
    return data["Close"]


def predict_prices(prices, days_ahead):

    # Gives each trading day a number so the model can use it
    days = np.arange(len(prices)).reshape(-1, 1)
    prices_list = prices.values

    # Teaches the model how the stock price has changed over time.
    model = LinearRegression()
    model.fit(days, prices_list)

    # Uses the model to estimate the prices for upcoming days.
    future_days = np.arange(
        len(prices), len(prices) + days_ahead
    ).reshape(-1, 1)

    predictions = model.predict(future_days)

    # Makes the dates for the predicted prices, skipping weekends.
    future_dates = pd.bdate_range(
        start=prices.index[-1],
        periods=days_ahead + 1
    )[1:]

    return pd.Series(predictions, index=future_dates)


def show_chart(ticker, prices, future_prices)

    plt.figure(figsize=(14, 7))

    # Shows the stock's actual prices.
    plt.plot(
        prices.index,prices.values,label="Past Prices")

    # Shows the predicted prices in orange.
    plt.plot(
        future_prices.index,
        future_prices.values,
        label="Predicted Prices",
        linestyle=(0, (1, 10)),
        linewidth=5,
        color="tab:orange")

    plt.title(f"{ticker} Stock Price Prediction")
    plt.xlabel("Date")
    plt.ylabel("Price (USD)")

    # Dates easier to read on the x axis.
    plt.gca().xaxis.set_major_formatter(
        mdates.DateFormatter("%m/%d/%Y")
    )

    plt.xticks(rotation=45)
    plt.tight_layout()

    # Labels the last predicted price on graph.
    last_date = future_prices.index[-1]
    last_price = future_prices.iloc[-1]

    plt.annotate(
        f"${last_price:,.2f}\n{last_date.strftime('%m/%d/%Y')}",
        xy=(last_date, last_price),
        xytext=(-2, 0),
        textcoords="offset points",
        fontsize=12,
        color="tab:orange",
        va="center"
    )

    plt.legend()
    plt.show()


def main():
    # Asks user which stock they want to look up.
    ticker = input("Enter a stock ticker (for example AAPL): ").upper()

    # Asks how many business days into the future to predict.
    while True:
        try:
            days_ahead = int(input("How many days ahead would you like to predict (1-9999)? "))
            if days_ahead > 0 and days_ahead < 10000 :
                break
            else:
                print("Enter a number greater than 0")

        except ValueError:
            print("Invalid. Please enter a whole number")

    # Gets the stock's information.
    prices = get_stock_data(ticker)

    # Checks whether any stock information was found.
    if prices.empty:
        print("***********************************************************")
        print("No stock data found. Please check the ticker and try again.")
        print("***********************************************************")
        return

    # Makes the predictions
    future_prices = predict_prices(prices, days_ahead)

    # Prints the latest price and predicted price.
    print(f"\nLatest stock price: ${prices.iloc[-1]:.2f}")

    print(f"Predicted price in {days_ahead} business days: "
        f"${future_prices.iloc[-1]:.2f}")

    # Display the graph.
    show_chart(ticker, prices, future_prices)

# Start the program.
main()
