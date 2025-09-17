import os
import requests
import json
from dateutil import parser
from src.constant import (API_KEY,ALPHA_VANTAGE_API_URL,STR_TIME_SERIES_DAILY,TIME_SERIES_DAILY_KEY,CLOSE_KEY)

class StockPrice:

    def __init__(self,API=API_KEY,url:str=ALPHA_VANTAGE_API_URL):
        self.API=API
        self.url=url   

    
    def get_data(self,s):

        if not s:
            raise ValueError("symbol cannot be empty or none")      

       
        query_parameters = {
            "function": STR_TIME_SERIES_DAILY,
            "symbol": s.upper(),
            "apikey": API_KEY
        }

        try:
            response = requests.get(self.url, params=query_parameters)
            fetched_data = response.json()
            return fetched_data  
        
        except Exception as e:
            print(f"Invalid Json respone for {symbol}:{e}")
        
    def stock_value(self,data_value):    
        value=TIME_SERIES_DAILY_KEY
        
        try:
            if value in data_value:
                 key_list=list(data_value[value].keys())
                 key=max(key_list)
                 if key in data_value[value]:
                    return data_value[value][key][CLOSE_KEY]
                 
        except:
            raise ValueError("Data is not available on {key}")
        

