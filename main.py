# import os
# import requests
# import json
# from dateutil import parser
# from dotenv import load_dotenv

# load_dotenv()
# API_KEY = os.environ.get("API_KEY")

# class StockPrice:

#     def __init__(self,API=API_KEY,url:str="https://www.alphavantage.co/query"):
#         self.API=API
#         self.url=url   

    
#     def get_data(self,s):

#         if not s:
#             raise ValueError("symbol cannot be empty or none")      

#         # symbol = s.upper()
#         query_parameters = {
#             "function": "TIME_SERIES_DAILY",
#             "symbol": s.upper(),
#             "apikey": API_KEY
#         }

#         try:
#             response = requests.get(self.url, params=query_parameters)
#             fetched_data = response.json()
#             return fetched_data  
        
#         except Exception as e:
#             print(f"Invalid Json respone for {symbol}:{e}")
        
#     def stock_value(self,data_value):    
#         value="Time Series (Daily)"
#         # key_list=list(data_value['Time Series (Daily)'].keys())
#         # key=max(key_list)

#         try:
#             if value in data_value:
#                  key_list=list(data_value[value].keys())
#                  key=max(key_list)
#                  if key in data_value[value]:
#                     return data_value[value][key]["4. close"]
                 
#         except:
#             raise ValueError("Data is not available on {key}")
        


# def main():
#     stock=StockPrice(API_KEY)
#     value="AAPL"

#     try:
#         # value=input("company symbol:")
#         data=stock.get_data(value)
#         print(stock.stock_value(data))
    
#     except Exception as global_exception:
#         print(f"Global Exception Occured: {global_exception}")


# if __name__ =="__main__":
#     main()




from src.stockmarket import StockPrice
def main():
    stock=StockPrice()
    value="AAPL"

    try:
        data=stock.get_data(value)
        print(stock.stock_value(data))
    
    except Exception as global_exception:
        print(f"Global Exception Occured: {global_exception}")


if __name__ =="__main__":
    main()