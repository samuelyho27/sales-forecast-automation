# 📈 Sales Forecast Automation

Automated sales forecasting system that uses historical weekly sales data to predict future trends, generate reports, and deliver them via email — with AI-generated summaries.

---

## 🔍 Project Overview

This project:

- Loads and analyzes historical sales data
- Uses **Facebook Prophet** to forecast future sales
- Automatically generates a **PDF report** with visualizations and AI-generated summary
- Sends the report to stakeholders via **email**
- Can be scheduled weekly with a task scheduler (`cron`, Task Scheduler, etc.)

---

## 🗂️ Project Structure

```
sales_forecast_automation/
│
├── data/                        # Input data files (CSV)
│   └── Sales_Transactions_Dataset_Weekly.csv
│
├── src/                         # Main source code
│   ├── load_data.py             # Load and preprocess data
│   ├── forecast.py              # Forecast using Prophet
│   ├── summarize.py             # AI-generated summary (OpenAI)
│   ├── report.py                # Generate PDF report
│   └── emailer.py               # Send report via email
│
├── outputs/                     # Auto-generated reports & plots
│   └── sales_forecast_report.pdf
│
├── .env.example                 # Environment variable template
├── requirements.txt             # Project dependencies
├── .gitignore                   # Files to exclude from Git
├── main.py                      # Entry point to run the automation
├── README.md                    # You are here
└── LICENSE                      # Optional (MIT or your choice)
```

---

## ⚙️ Setup Instructions

### 1. Clone the repo

```bash
git clone https://github.com/samuelyho27/sales_forecast_automation.git
cd sales_forecast_automation
```

### 2. Create a virtual environment (optional but recommended)

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure your environment variables

- Create a `.env` file based on `.env.example`
- Add your OpenAI API key, email settings, etc.

---

## 🚀 Run the Project

```bash
python main.py
```

---

## 📬 Automate Weekly Report

Use a task scheduler (`cron`, Windows Task Scheduler, etc.) to run `main.py` weekly and deliver reports automatically.

---

## 🧠 Technologies Used

- `pandas`, `matplotlib` — data analysis and visualization
- `prophet` — time-series forecasting
- `openai`, `httpx` — AI-generated summary
- `fpdf` — PDF report generation
- `smtplib`, `email` — email automation

---

## ✅ Features

- 📊 Weekly sales forecast using Prophet
- 🤖 Smart AI-generated summaries via GPT
- 📄 Clean, professional PDF report generation
- 📧 Automated email delivery

---

## 📝 License

This project is licensed under the MIT License.
