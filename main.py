import sys
from data_fetcher import fetch_stock_data
from analysis import calculate_statistics, calculate_sma, calculate_ema, calculate_rsi, calculate_macd
from visualization import plot_line_chart, plot_candlestick_chart, plot_with_indicators
from utils import export_to_csv, export_to_excel


def main():
    """
    Main function to run the Stock Market Analyzer.
    """
    print("Welcome to the Stock Market Analyzer!")

    # User input
    ticker = input("Enter stock ticker (e.g., AAPL): ").upper()
    start_date = input("Enter start date (YYYY-MM-DD): ")
    end_date = input("Enter end date (YYYY-MM-DD): ")

    # Fetch data
    print("Fetching data...")
    data = fetch_stock_data(ticker, start_date, end_date)
    if data is None:
        print("Failed to fetch data. Exiting.")
        sys.exit(1)

    print(f"Data fetched for {ticker} from {start_date} to {end_date}.")

    # Calculate statistics
    stats = calculate_statistics(data)
    print("Basic Statistics:")
    for key, value in stats.items():
        if isinstance(value, (int, float)):
            print(f"{key.capitalize()}: {value:.2f}")
        else:
            print(f"{key.capitalize()}: {value}")

    # Calculate indicators
    sma = calculate_sma(data)
    ema = calculate_ema(data)
    rsi = calculate_rsi(data)
    macd, macd_signal, macd_diff = calculate_macd(data)

    # Visualization options
    print("\nVisualization Options:")
    print("1. Line Chart")
    print("2. Candlestick Chart")
    print("3. Chart with Indicators")
    choice = input("Choose visualization (1-3): ")

    if choice == '1':
        plot_line_chart(data, title=f"{ticker} Price Trend")
    elif choice == '2':
        plot_candlestick_chart(data, title=f"{ticker} Candlestick Chart")
    elif choice == '3':
        plot_with_indicators(data, sma=sma, ema=ema, rsi=rsi,
                             title=f"{ticker} with Indicators")
    else:
        print("Invalid choice.")

    # Export options
    export_choice = input("Export data? (csv/excel/no): ").lower()
    if export_choice == 'csv':
        export_to_csv(data, f"{ticker}_data")
    elif export_choice == 'excel':
        export_to_excel(data, f"{ticker}_data")
    else:
        print("No export selected.")

    print("Analysis complete!")


if __name__ == "__main__":
    main()
