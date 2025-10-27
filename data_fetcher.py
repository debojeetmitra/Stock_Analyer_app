import yfinance as yf
import pandas as pd


def fetch_stock_data(ticker, start_date, end_date):
    """
    Fetch historical stock data for a given ticker and date range.

    Parameters:
    ticker (str): Stock ticker symbol (e.g., 'AAPL')
    start_date (str): Start date in 'YYYY-MM-DD' format
    end_date (str): End date in 'YYYY-MM-DD' format

    Returns:
    pd.DataFrame: Historical stock data with OHLC and volume
    """
    try:
        data = yf.download(ticker, start=start_date,
                           end=end_date, auto_adjust=False)
        if data.empty:
            raise ValueError(
                f"No data found for ticker {ticker} in the given date range.")
        return data
    except Exception as e:
        print(f"Error fetching data: {e}")
        return None
