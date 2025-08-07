from prophet import Prophet

def forecast_sales(df, weeks_ahead=4):
    model = Prophet()
    model.fit(df)

    future = model.make_future_dataframe(periods=weeks_ahead, freq='W')
    forecast = model.predict(future)

    return model, forecast