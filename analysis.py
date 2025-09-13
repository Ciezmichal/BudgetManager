import pandas as pd
from dateutil.relativedelta import relativedelta
from constants import CATEGORY_LIST
from data_manager import load_data


def daily_sum(date):

    # Calculate the total expenses for a given day.

    df = load_data()
    date = pd.to_datetime(date)
    return round(df.loc[df["date"] == date]["amount"].sum(), 2)


def categories_sum(month):

    # Calculate monthly expenses per category.

    df = load_data()
    current_month = month
    next_month = current_month + relativedelta(months=1)
    df_month = df.loc[(df["date"] >= pd.to_datetime(month)) & (df["date"] < pd.to_datetime(next_month))]

    monthly_sum_series = {}

    for cat in CATEGORY_LIST:
        total = round(df_month.loc[df["category"] == cat]["amount"].sum(), 2)
        monthly_sum_series[cat] = total
    return monthly_sum_series