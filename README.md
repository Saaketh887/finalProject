# finalProject

Stock Price Prediction

Project by: Saaketh Vemuri

Year: 2026

Project:

The Stock Price Prediction is a Python program that allows users to enter a stock ticker and estimate what its stock price might be in the future.

The program downloads stocks from its historical pricing from Yahoo Finance, uses Linear Regression which is a machine learning technique used to predict future prices and display results in a chart.

Features:

Allows users to input their own stock ticker.

Gets the last year's closing prices for the stock.

Analyzes the historical prices using Linear Regression.

Allows users to specify the number of business days into the future to predict.

Plots historical and predicted prices on a graph.

Shows the most recent closing price for the stock as well as the final predicted price.

Shows dates below the graph to aid understanding.

Technologies used:

Python

Yahoo Finance

Pandas

NumPy

Matplotlib

Scikit-learn

How to Run the Program:

First, install these python libraries: pip install yfinance pandas numpy matplotlib scikit-learn

Next, download the stock.py file and run it: python stock.py

Enter the stock ticker when prompted and enter the number of business days into the future that you wish the software to predict.

The program will show the current price of the stock, the predicted future price, and a graph depicting the comparison between past prices and predicted prices.
