import matplotlib.pyplot as plt
from utils import export_to_csv, export_to_excel
from visualization import plot_line_chart, plot_candlestick_chart, plot_with_indicators
from analysis import calculate_statistics, calculate_sma, calculate_ema, calculate_rsi, calculate_macd
from data_fetcher import fetch_stock_data
import streamlit as st
import pandas as pd
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

st.title("Stock Market Analyzer Dashboard")

# Sidebar inputs
st.sidebar.header("Input Parameters")
ticker = st.sidebar.text_input("Stock Ticker", "AAPL").upper()
start_date = st.sidebar.date_input("Start Date", pd.to_datetime("2023-01-01"))
end_date = st.sidebar.date_input("End Date", pd.to_datetime("2023-10-01"))

if st.sidebar.button("Analyze"):
    # Fetch data
    data = fetch_stock_data(ticker, start_date.strftime(
        "%Y-%m-%d"), end_date.strftime("%Y-%m-%d"))
    if data is not None:
        st.success(f"Data fetched for {ticker}")

        # Display data
        st.subheader("Stock Data")
        st.dataframe(data.tail())

        # Statistics
        stats = calculate_statistics(data)
        st.subheader("Statistics")
        st.write(stats)

        # Indicators
        sma = calculate_sma(data)
        ema = calculate_ema(data)
        rsi = calculate_rsi(data)
        macd, macd_signal, macd_diff = calculate_macd(data)

        # Visualization
        st.subheader("Visualization")
        chart_type = st.selectbox(
            "Chart Type", ["Line Chart", "Candlestick", "With Indicators"])
        if chart_type == "Line Chart":
            fig = plt.figure(figsize=(12, 6))
            plt.plot(data.index, data['Close'], label='Close Price')
            plt.title(f"{ticker} Price Trend")
            plt.xlabel('Date')
            plt.ylabel('Price')
            plt.legend()
            plt.grid(True)
            st.pyplot(fig)
        elif chart_type == "Candlestick":
            fig, ax = plt.subplots(figsize=(12, 6))
            data_ohlc = data[['Open', 'High', 'Low', 'Close']].copy()
            data_ohlc['Date'] = mdates.date2num(data.index.to_pydatetime())
            candlestick_ohlc(ax, data_ohlc[[
                             'Date', 'Open', 'High', 'Low', 'Close']].values, width=0.6, colorup='g', colordown='r')
            ax.xaxis_date()
            ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m-%d'))
            plt.title(f"{ticker} Candlestick")
            plt.xlabel('Date')
            plt.ylabel('Price')
            plt.xticks(rotation=45)
            plt.grid(True)
            st.pyplot(fig)
        elif chart_type == "With Indicators":
            fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 10), sharex=True)
            ax1.plot(data.index, data['Close'],
                     label='Close Price', color='blue')
            if sma is not None:
                ax1.plot(data.index, sma, label='SMA(20)', color='orange')
            if ema is not None:
                ax1.plot(data.index, ema, label='EMA(50)', color='green')
            ax1.set_title(f"{ticker} with Indicators")
            ax1.set_ylabel('Price')
            ax1.legend()
            ax1.grid(True)
            if rsi is not None:
                ax2.plot(data.index, rsi, label='RSI(14)', color='purple')
                ax2.axhline(70, color='red', linestyle='--',
                            label='Overbought')
                ax2.axhline(30, color='green',
                            linestyle='--', label='Oversold')
                ax2.set_ylabel('RSI')
                ax2.legend()
                ax2.grid(True)
            plt.xticks(rotation=45)
            st.pyplot(fig)

        # Export
        if st.button("Export to CSV"):
            export_to_csv(data, f"{ticker}_data")
            st.success("Exported to CSV")
        if st.button("Export to Excel"):
            export_to_excel(data, f"{ticker}_data")
            st.success("Exported to Excel")
    else:
        st.error("Failed to fetch data")
