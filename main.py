import os
import matplotlib.pyplot as plt

from src.load_data import load_and_prepare_data
from src.forecast import forecast_sales
from src.summarize import generate_forecast_summary
from src.report import create_pdf_report
from src.emailer import send_email_report


def main():
    product_code, product_sales = load_and_prepare_data("data/Sales_Transactions_Dataset_Weekly.csv")
    model, forecast = forecast_sales(product_sales)
    summary = generate_forecast_summary(forecast)
    create_pdf_report(summary)

    # Create output directory if it doesn't exist
    os.makedirs("outputs", exist_ok=True)

    # Save forecast plot
    model.plot(forecast)
    plt.title("Sales Forecast for Next 4 Weeks")
    plt.tight_layout()
    plt.savefig("outputs/forecast_plot.png")

    # Send the email report
    send_email_report()


if __name__ == "__main__":
    main()