import pandas as pd
from mplfinance.original_flavor import candlestick_ohlc
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend


def plot_line_chart(data, title="Stock Price Trend"):
    """
    Plot a line chart of stock closing prices.

    Parameters:
    data (pd.DataFrame): Stock data with 'Close' column
    title (str): Title for the chart
    """
    plt.figure(figsize=(12, 6))
    plt.plot(data.index, data['Close'], label='Close Price')
    plt.title(title)
    plt.xlabel('Date')
    plt.ylabel('Price')
    plt.legend()
    plt.grid(True)
    plt.savefig(f"{title.replace(' ', '_')}.png")
    plt.close()  # Close the figure to free memory
    print(f"Chart saved as {title.replace(' ', '_')}.png")


def plot_candlestick_chart(data, title="Candlestick Chart"):
    """
    Plot a candlestick chart for OHLC data.

    Parameters:
    data (pd.DataFrame): Stock data with OHLC columns
    title (str): Title for the chart
    """
    # Prepare data for candlestick
    data_ohlc = data[['Open', 'High', 'Low', 'Close']].copy()
    data_ohlc['Date'] = mdates.date2num(data.index.to_pydatetime())

    fig, ax = plt.subplots(figsize=(12, 6))
    candlestick_ohlc(ax, data_ohlc[['Date', 'Open', 'High', 'Low',
                     'Close']].values, width=0.6, colorup='g', colordown='r')
    ax.xaxis_date()
    ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m-%d'))
    plt.title(title)
    plt.xlabel('Date')
    plt.ylabel('Price')
    plt.xticks(rotation=45)
    plt.grid(True)
    plt.savefig(f"{title.replace(' ', '_')}.png")
    plt.close()  # Close the figure to free memory
    print(f"Chart saved as {title.replace(' ', '_')}.png")


def plot_with_indicators(data, sma=None, ema=None, rsi=None, title="Stock with Indicators"):
    """
    Plot stock price with technical indicators overlay.

    Parameters:
    data (pd.DataFrame): Stock data
    sma (pd.Series): SMA values
    ema (pd.Series): EMA values
    rsi (pd.Series): RSI values
    title (str): Title for the chart
    """
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 10), sharex=True)

    # Price chart
    ax1.plot(data.index, data['Close'], label='Close Price', color='blue')
    if sma is not None:
        ax1.plot(data.index, sma, label='SMA(20)', color='orange')
    if ema is not None:
        ax1.plot(data.index, ema, label='EMA(50)', color='green')
    ax1.set_title(title)
    ax1.set_ylabel('Price')
    ax1.legend()
    ax1.grid(True)

    # RSI chart
    if rsi is not None:
        ax2.plot(data.index, rsi, label='RSI(14)', color='purple')
        ax2.axhline(70, color='red', linestyle='--', label='Overbought')
        ax2.axhline(30, color='green', linestyle='--', label='Oversold')
        ax2.set_ylabel('RSI')
        ax2.legend()
        ax2.grid(True)

    plt.xticks(rotation=45)
    plt.savefig(f"{title.replace(' ', '_')}.png")
    plt.close()  # Close the figure to free memory
    print(f"Chart saved as {title.replace(' ', '_')}.png")
