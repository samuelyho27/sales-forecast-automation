import pandas as pd
from datetime import timedelta

def load_and_prepare_data(filepath: str):
    df = pd.read_csv(filepath)
    product_code = df.iloc[0, 0]
    weekly_sales = df.iloc[0, 1:53]

    start_date = pd.to_datetime("2023-01-01")
    dates = [start_date + timedelta(weeks=i) for i in range(len(weekly_sales))]

    product_sales = pd.DataFrame({
        'ds': dates,
        'y': weekly_sales.values
    })

    return product_code, product_sales