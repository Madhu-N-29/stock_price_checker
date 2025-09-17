import os
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.environ.get("API_KEY")
ALPHA_VANTAGE_API_URL="https://www.alphavantage.co/query"
STR_TIME_SERIES_DAILY="TIME_SERIES_DAILY"
TIME_SERIES_DAILY_KEY="Time Series (Daily)"
CLOSE_KEY="4. close"
