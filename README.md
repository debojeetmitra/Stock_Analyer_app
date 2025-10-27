# Stock Market Analyzer

A Python-based tool for fetching, analyzing, and visualizing stock market data. This project helps traders, investors, and enthusiasts make data-driven decisions by providing real-time or historical stock data, technical indicators, and visualizations.

## Features

- **Data Fetching**: Retrieve historical stock data from Yahoo Finance for any ticker and date range.
- **Statistical Analysis**: Calculate basic statistics like mean, variance, and daily change.
- **Technical Indicators**: Compute SMA, EMA, RSI, and MACD.
- **Visualization**: Plot line charts, candlestick charts, and overlays with indicators.
- **Export**: Save data to CSV or Excel files.
- **Interactive Dashboard**: Optional Streamlit-based dashboard for interactive analysis.

## Installation

1. Clone or download the project.
2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

## Usage

### CLI Application

Run the main script:

```
python main.py
```

Follow the prompts to enter a stock ticker (e.g., AAPL), start and end dates, and choose visualization and export options.

### Dashboard (Optional)

Run the Streamlit dashboard:

```
streamlit run dashboard/app.py
```

## Project Structure

```
StockMarketAnalyzer/
│
├── main.py                # CLI entry point
├── data_fetcher.py        # Data fetching functions
├── analysis.py            # Analysis and indicators
├── visualization.py       # Plotting functions
├── utils.py               # Helper functions
├── requirements.txt       # Dependencies
├── README.md              # This file
└── dashboard/             # Streamlit dashboard
    └── app.py
```

## Dependencies

- yfinance: For fetching stock data
- pandas: Data manipulation
- matplotlib: Plotting
- ta: Technical analysis indicators
- streamlit: Interactive dashboard (optional)

## Example

Fetch data for AAPL from 2023-01-01 to 2023-10-01, calculate indicators, visualize with candlestick chart and overlays, and export to CSV.

## Future Enhancements

- Price alerts
- Machine learning predictions (LSTM, ARIMA)
- Portfolio tracking
- Email/Telegram notifications
- Integration with other APIs (Alpha Vantage, IEX Cloud)

## License

This project is open-source. Feel free to contribute or modify.
