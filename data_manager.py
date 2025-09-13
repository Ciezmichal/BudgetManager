import pandas as pd

FILEPATH = "ExpensesData.csv"
COLUMNS = ["date", "amount", "category", "description"]

def load_data(filepath = FILEPATH):

    # load expense data from CSV file.

    try:
        df = pd.read_csv(filepath, parse_dates=["date"])
        df["amount"] = pd.to_numeric(df["amount"], errors="coerce")

    except FileNotFoundError:
        df = pd.DataFrame(columns=COLUMNS)

    return df


def save_data(df, filepath=FILEPATH):

    # save expense data to CSV file.

    df.to_csv(filepath, index=False)