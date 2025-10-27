import pandas as pd


def export_to_csv(data, filename):
    """
    Export data to CSV file.

    Parameters:
    data (pd.DataFrame): Data to export
    filename (str): Output filename (without extension)
    """
    data.to_csv(f"{filename}.csv")
    print(f"Data exported to {filename}.csv")


def export_to_excel(data, filename):
    """
    Export data to Excel file.

    Parameters:
    data (pd.DataFrame): Data to export
    filename (str): Output filename (without extension)
    """
    data.to_excel(f"{filename}.xlsx", engine='openpyxl')
    print(f"Data exported to {filename}.xlsx")


def parse_date(date_str):
    """
    Parse date string to datetime object.

    Parameters:
    date_str (str): Date in 'YYYY-MM-DD' format

    Returns:
    pd.Timestamp: Parsed date
    """
    return pd.to_datetime(date_str)
