





**Stock Price Prediction**

Project by: Saaketh Vemuri

**Project**:

The Stock Price Prediction is a Python program that allows users to enter a stock ticker and estimate what its stock price might be in the future.

The program downloads stocks from its historical pricing from Yahoo Finance, uses Linear Regression which is a machine learning technique used to predict future prices and display results in a chart.

**Features**:

Allows users to input their own stock ticker.

Gets the last year's closing prices for the stock.

Analyzes the historical prices using Linear Regression.

Allows users to specify the number of business days into the future to predict.

Plots historical and predicted prices on a graph.

Shows the most recent closing price for the stock as well as the final predicted price.

Shows dates below the graph to aid understanding.

**Technologies Used**:

Python

Yahoo Finance

Pandas

NumPy

Matplotlib

Scikit-learn

**How to Run the Program**:

First, install these python libraries: pip install yfinance pandas numpy matplotlib scikit-learn

Next, download the stock.py file and run it: python stock.py

Enter the stock ticker when prompted and enter the number of business days into the future that you wish the software to predict.

The program will show the current price of the stock, the predicted future price, and a graph depicting the comparison between past prices and predicted prices.

**Challenges and What I Learned**:

One of the challenges I faced when making this project was finding out how to use historical stock market data and make future predictions

I needed to figure out how to download stock data using yfinance library and organize the data to use in the machine learning algorithm.

Another problem was creating a chart that would show both the historical and the predicted prices. I made the chart to the user's preference, so I made the dates, and formatted the predicted price line, and showing the final predicted price on the chart.

I also worked on making the program easier to use by making the user to put in their own stock ticker and choose how many days ahead they wanted to predict. I also put boundaries on the user's input to make sure that the program didn't accept any incorrect numbers.

Thought this project, I have learned a lot of python libraries that can be used as resources. Also, the Linear Regression machine learning and how that is used on the real world. I also learned that putting comments in the program first makes the program a lot more organized to write.

**Limitations**: 

The program uses Linear Regression, which looks at the historical price trends to estimate future prices. There are a lot of independent variables that can change the price for many reasons, so the predictions aren't exactly accurate.

**Video**:

https://drive.google.com/file/d/1veEXlpzcsHlaLm9Idc-GE2Ulext_ZTZa/view?usp=sharing



