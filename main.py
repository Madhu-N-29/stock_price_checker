print ("hi")
import pandas as pd
import requests
import json
from datetime import datetime 
from dateutil import parser
from data import data

# replace the "demo" apikey below with your own key from https://www.alphavantage.co/support/#api-key
# r = requests.get(url)
# data = r.json()


# print(data['Time Series (Daily)'].keys())

# df = pd.DataFrame.from_dict(data['Time Series (Daily)'], orient='index')
# # date=input("YYYY-MM-DD")
# # print(df.columns)
# df.index=pd.to_datetime(df.index)
# print(df.loc['2025-05-16'])

# time--alphabetical order ,
# sr=pd.json_normalize(data)
# sr= pd.Series(data)



print(json.dumps(data,indent=4)) 

key_list=list(data[ 'Time Series (Daily)'].keys())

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


def date_conv(t):
    result=parser.parse(t).date().isoformat()
    return result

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


