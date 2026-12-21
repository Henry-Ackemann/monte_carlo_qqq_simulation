# Monte Carlo Stock Price Simulator (QQQ)
This Python simulation models 100 possible 252 trading day price paths for QQQ based on 5 years of historical data. 
I built this to combine IB Mathmatics HL concepts to real financial data using python.

## How It Works
The historical data is obtained ising yfinance: I donloaded 5 years of closing prices for QQQ and calculated the daily percentage of returns.
I calculated the mean and volatility using the mean daily return (mu) and the standard deviation (sigma).
The Monte Carlo Simulation ran 1000 252 day futures by taking random daily returns from a normal distribution and compounding the price day by day/

