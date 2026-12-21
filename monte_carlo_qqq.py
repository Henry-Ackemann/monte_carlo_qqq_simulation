import yfinance
import numpy
import matplotlib.pyplot
## This project is for the QQQ ETF
ticker = "QQQ"
## Getting last 5 years of QQQ history
cprices = yfinance.download("QQQ", period = "5y")["Close"].squeeze()
returns = cprices.pct_change().dropna()
## Calculating mean and standard deviation
mu = returns.mean()
sigma = returns.std()
last_price = cprices.iloc[-1]

ending_prices = []
## Simulating a year of QQQ potential 1000 times
for sim in range(1000):

    rand_returns = numpy.random.normal(mu, sigma, 252)
    path = [float(last_price)]
    for i in rand_returns:
        yesterday_price = path[-1]
        today_price = yesterday_price * (1 + i)
        path.append(today_price)
    ending_prices.append(path[-1])
    matplotlib.pyplot.plot(path, alpha=0.3)
## Labeling
matplotlib.pyplot.title(f"Monte Carlo Simulation: 1-year {ticker} Price Paths")
matplotlib.pyplot.xlabel("Trading Days")
matplotlib.pyplot.ylabel("Price ($)")
matplotlib.pyplot.show()

ending_prices = numpy.array(ending_prices)
print(numpy.median(ending_prices))
print(numpy.percentile(ending_prices, 5))
print(numpy.mean(ending_prices > float(last_price) * 1.15) * 100)
