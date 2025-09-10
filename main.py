import os
import requests
import json
from datetime import datetime 
from dateutil import parser
from data import data

from dotenv import load_dotenv

load_dotenv()

API_KEY = os.environ.get("API_KEY")


def date_conv(t):
    result=parser.parse(t).date().isoformat()
    return result

def value_list(ft):
    if ft.upper()=='O':
        return "1. open"
    elif ft.upper()=='H':
        return "2. high"
    elif ft.upper()=='L':
        return "3. low"
    elif ft.upper()=='C':
        return "4. close"
    elif ft.upper()=='V':
        return "5. volume"
    else :
        return None

def main():

    symbol = "IBM"

    url = f"https://www.alphavantage.co/query?function=TIME_SERIES_DAILY&symbol={symbol}&apikey={API_KEY}"

    # response = requests.get(url)
    # data = response.json()

    print(json.dumps(data,indent=4)) 
    # print(data.keys())

    key_list=list(data['Time Series (Daily)'].keys())

    date=[]

    for dt in key_list:
        d=date_conv(dt)
        date.append(d)

    value=input("yyyy-mm-dd:")
    key=date_conv(value)

    obj=input("press 'O' for open value,press 'H' for high value,press 'L' for Low value,press 'c' for close value,press 'v' for volume value:")
    field=value_list(obj)

    if key in date and field:
        print(data['Time Series (Daily)'][key][field])
    else:
        print("Not available")


if __name__ =="__main__":
    main()