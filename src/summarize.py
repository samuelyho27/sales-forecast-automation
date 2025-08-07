import os
import openai
import httpx
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
MODEL = os.getenv("MODEL")

http_client = httpx.Client(verify=False)
client = openai.OpenAI(api_key=OPENAI_API_KEY, http_client=http_client)


def generate_forecast_summary(forecast_df):
    latest = forecast_df[['ds', 'yhat']].tail(4)

    text = "\n".join(
        [f"{row['ds'].date()}: {round(row['yhat'])} units predicted" for _, row in latest.iterrows()]
    )

    prompt = (
        f"Here is the sales forecast for the next 4 weeks:\n{text}\n"
        f"Write a short business summary of this forecast."
    )

    response = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}],
        temperature=0.5,
        max_tokens=150
    )

    return response.choices[0].message.content