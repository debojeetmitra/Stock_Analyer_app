import pandas as pd
import ta


def calculate_statistics(data):
    """
    Calculate basic statistical measures for the stock data.

    Parameters:
    data (pd.DataFrame): Stock data with 'Close' column

    Returns:
    dict: Dictionary with mean, variance, daily change
    """
    if 'Close' not in data.columns:
        raise ValueError("Data must contain 'Close' column")

    close_prices = data['Close'].squeeze()
    stats = {
        'mean': close_prices.mean(),
        'variance': close_prices.var(),
        'daily_change': close_prices.pct_change().mean()
    }
    return stats


def calculate_sma(data, window=20):
    """
    Calculate Simple Moving Average (SMA).

    Parameters:
    data (pd.DataFrame): Stock data with 'Close' column
    window (int): Window size for SMA

    Returns:
    pd.Series: SMA values
    """
    return ta.trend.sma_indicator(data['Close'].squeeze(), window=window)


def calculate_ema(data, window=50):
    """
    Calculate Exponential Moving Average (EMA).

    Parameters:
    data (pd.DataFrame): Stock data with 'Close' column
    window (int): Window size for EMA

    Returns:
    pd.Series: EMA values
    """
    return ta.trend.ema_indicator(data['Close'].squeeze(), window=window)


def calculate_rsi(data, window=14):
    """
    Calculate Relative Strength Index (RSI).

    Parameters:
    data (pd.DataFrame): Stock data with OHLC columns
    window (int): Window size for RSI

    Returns:
    pd.Series: RSI values
    """
    return ta.momentum.rsi(data['Close'].squeeze(), window=window)


def calculate_macd(data):
    """
    Calculate MACD (Moving Average Convergence Divergence).

    Parameters:
    data (pd.DataFrame): Stock data with 'Close' column

    Returns:
    tuple: (MACD line, Signal line, Histogram)
    """
    macd = ta.trend.macd(data['Close'].squeeze())
    macd_signal = ta.trend.macd_signal(data['Close'].squeeze())
    macd_diff = ta.trend.macd_diff(data['Close'].squeeze())
    return macd, macd_signal, macd_diff
