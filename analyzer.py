import numpy as np
import pandas as pd
import yfinance as yf
import datetime

def run(ticker) -> None:
    """ Fetch stock prices within the last year for ticker, calulate and display data. """
    
    START_DATE = (datetime.date.today() - datetime.timedelta(days=365)).isoformat()
    END_DATE = datetime.date.today().isoformat()

    prices = get_stock_prices(ticker, START_DATE, END_DATE)
    if prices is None or len(prices) == 0:
        print("Empty dataset!")
        return
    data = analyze_prices(prices)
    print_data(data, ticker)


def get_stock_prices(ticker : str, start : str, end : str) -> np.ndarray | None:
    """ Fetch stock data from YFinance """

    try:
        df = yf.download(ticker, start, end)
        prices = df['Close'].to_numpy()
    except Exception as e:
        print('Error fetching data: ', e)
        return None
    return prices

def analyze_prices(prices : np.ndarray) -> dict:
    """ Analyze data and return math basics. """

    mean = prices.mean()
    median = np.median(prices)
    std_dev = prices.std()
    min = prices.min()
    max = prices.max()
    percentile = np.percentile(prices, [25, 75])
    variance = np.var(prices)

    response = {
        'mean': mean,
        'median': median,
        'std_dev': std_dev,
        'min': min,
        'max': max,
        'percentile': percentile,
        'variance': variance,
    }
    return response

def print_data(data : dict, name : str) -> None:
    """ Loops dict, displaying all data. """

    print(f"Current data for {name}:")
    for key, value in data.items():
        print(f"{key}: {value}")

run('AAPL')