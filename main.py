import os
import requests
import json
from dateutil import parser

from dotenv import load_dotenv

load_dotenv()

API_KEY = os.environ.get("API_KEY")

def get_data(s):
    symbol = s.upper()
    url = f"https://www.alphavantage.co/query?function=TIME_SERIES_DAILY&symbol={symbol}&apikey={API_KEY}"
    response = requests.get(url)
    fetched_data = response.json()
    return fetched_data


def date_conv(t):
    result=parser.parse(t).date().isoformat()
    return result


def stock_value(data_value):
    data_list=list(data_value.keys())
    value="Time Series (Daily)"

    key_list=list(data_value['Time Series (Daily)'].keys())
    key=max(key_list)

    if value in data_list:
        return data_value[value][key]["4. close"]
    else:
        return "Not available"


def main():
    try:
        value=input("company symbol:")
        data=get_data(value)
        print(stock_value(data))
    
    except Exception as global_exception:
        print(f"Global Exception Occured: {global_exception}")


if __name__ =="__main__":
    main()