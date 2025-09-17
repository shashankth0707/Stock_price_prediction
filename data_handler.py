# # import yfinance as yf
# # import pandas as pd
# # from datetime import datetime, timedelta

# # def get_stock_data(symbol, start_date, end_date):
# #     """
# #     Fetch stock data from Yahoo Finance API
# #     Returns dataframe and error message (if any)
# #     """
# #     try:
# #         # Add a buffer of days to ensure enough data for training
# #         start_date_obj = datetime.strptime(start_date, '%Y-%m-%d')
# #         buffer_start = (start_date_obj - timedelta(days=80)).strftime('%Y-%m-%d')
        
# #         # Download data
# #         df = yf.download(symbol, start=buffer_start, end=end_date)
        
# #         if df.empty:
# #             return None, f"No data found for symbol '{symbol}'. Please check the symbol and try again."
        
# #         if len(df) < 100:  # Minimum data requirement
# #             return None, f"Insufficient historical data for '{symbol}'. Need at least 100 days of data."
        
# #         # Filter to requested date range after download
# #         df = df.loc[start_date:]
        
# #         # Check again after filtering
# #         if len(df) < 60:  # Minimum for model training
# #             return None, f"Date range too short. Please select at least 60 trading days."
            
# #         return df, None
        
# #     except Exception as e:
# #         return None, f"Error fetching data: {str(e)}"

# # def get_stock_info(symbol):
# #     """Get basic information about a stock"""
# #     try:
# #         ticker = yf.Ticker(symbol)
# #         info = ticker.info
        
# #         # Return a subset of useful information
# #         return {
# #             'name': info.get('shortName', 'N/A'),
# #             'sector': info.get('sector', 'N/A'),
# #             'industry': info.get('industry', 'N/A'),
# #             'market_cap': info.get('marketCap', 'N/A'),
# #             'pe_ratio': info.get('trailingPE', 'N/A'),
# #             'dividend_yield': info.get('dividendYield', 'N/A'),
# #             'fifty_two_week_high': info.get('fiftyTwoWeekHigh', 'N/A'),
# #             'fifty_two_week_low': info.get('fiftyTwoWeekLow', 'N/A')
# #         }
        
# #     except Exception as e:
# #         return {'error': f"Could not retrieve information for {symbol}: {str(e)}"}
# import yfinance as yf
# import pandas as pd
# import sys
# import time

# def debug_yfinance():
#     """
#     Comprehensive debugging for yfinance issues
#     """
#     print("YFinance Debug Report")
#     print("====================")
    
#     # 1. Check yfinance version
#     print(f"YFinance version: {yf.__version__}")
    
#     # 2. Test with known working tickers
#     test_tickers = ["AAPL", "MSFT", "GOOG"]
#     print("\nTesting standard tickers...")
    
#     for symbol in test_tickers:
#         try:
#             print(f"\nTesting {symbol}:")
#             ticker = yf.Ticker(symbol)
            
#             # Test basic info
#             print(f"  Basic info: ", end="")
#             time.sleep(1)  # Add delay to avoid rate limiting
#             try:
#                 name = ticker.info.get('shortName', 'N/A')
#                 print(f"Success - {name}")
#             except Exception as e:
#                 print(f"Failed - {str(e)}")
            
#             # Test price history
#             print(f"  Price history: ", end="")
#             time.sleep(1)  # Add delay to avoid rate limiting
#             try:
#                 hist = ticker.history(period="5d")
#                 print(f"Success - {len(hist)} rows")
#             except Exception as e:
#                 print(f"Failed - {str(e)}")
                
#         except Exception as e:
#             print(f"  Complete ticker failure: {str(e)}")
    
#     # 3. Test your specific ticker
#     print("\nTest your specific ticker:")
#     symbol = input("Enter the stock symbol you're trying to use: ")
    
#     try:
#         print(f"\nTesting {symbol}:")
#         ticker = yf.Ticker(symbol)
        
#         # Test basic info
#         print(f"  Basic info: ", end="")
#         try:
#             time.sleep(1)  # Add delay to avoid rate limiting
#             info = ticker.info
#             if info and len(info) > 0:
#                 name = info.get('shortName', 'N/A')
#                 print(f"Success - {name}")
#                 print(f"  Available keys: {list(info.keys())[:5]}... (+ {len(info.keys())-5} more)")
#             else:
#                 print("Failed - Empty info dictionary")
#         except Exception as e:
#             print(f"Failed - {str(e)}")
        
#         # Test price history
#         print(f"  Price history: ", end="")
#         try:
#             time.sleep(1)  # Add delay to avoid rate limiting
#             hist = ticker.history(period="1mo")
#             if hist is not None and not hist.empty:
#                 print(f"Success - {len(hist)} rows")
#             else:
#                 print("Failed - No data returned")
#         except Exception as e:
#             print(f"Failed - {str(e)}")
            
#     except Exception as e:
#         print(f"  Complete ticker failure: {str(e)}")
    
#     # 4. Network connection test
#     print("\nTesting network connection to Yahoo Finance...")
#     try:
#         import requests
#         response = requests.get("https://finance.yahoo.com", timeout=5)
#         print(f"  Connection: {'Success' if response.status_code == 200 else 'Failed'} (Status code: {response.status_code})")
#     except Exception as e:
#         print(f"  Connection: Failed - {str(e)}")
        
#     # 5. System info
#     print("\nSystem information:")
#     print(f"  Python version: {sys.version}")
    
#     print("\nPossible solutions:")
#     print("1. Update yfinance: pip install --upgrade yfinance")
#     print("2. Check your internet connection")
#     print("3. Verify the stock symbol exists on Yahoo Finance")
#     print("4. For international stocks, try adding the exchange suffix (e.g., SONY.T)")
#     print("5. Yahoo Finance might be experiencing API issues or rate limiting")

# if __name__ == "__main__":
#     debug_yfinance()
import yfinance as yf
import pandas as pd
from datetime import datetime, timedelta
import time

def get_stock_info(symbol):
    """Get basic information about a stock"""
    try:
        # Add a short delay to avoid rate limiting
        time.sleep(1)
        
        # Create a new ticker instance
        ticker = yf.Ticker(symbol)
        
        # Add a more robust approach to get info
        try:
            # First attempt - standard method
            info = ticker.info
        except:
            # If that fails, try with a property check
            info = {}
            # Basic properties to check individually
            for prop in ['shortName', 'sector', 'industry', 'marketCap', 'trailingPE', 'dividendYield']:
                try:
                    info[prop] = getattr(ticker, prop, 'N/A')
                except:
                    info[prop] = 'N/A'
            
        # If we still don't have basic info, try to get price history to confirm symbol exists
        if not info or len(info) < 3:
            hist = ticker.history(period="1d")
            if hist is None or hist.empty:
                return {'error': f"Could not retrieve information for {symbol}. Symbol may not exist."}
            else:
                # We at least have price data, so return minimal info
                return {
                    'name': symbol,
                    'last_price': hist['Close'].iloc[-1] if not hist.empty else 'N/A',
                    'volume': hist['Volume'].iloc[-1] if not hist.empty else 'N/A',
                    'note': 'Limited information available'
                }
        
        # Return a subset of useful information
        return {
            'name': info.get('shortName', symbol),
            'sector': info.get('sector', 'N/A'),
            'industry': info.get('industry', 'N/A'),
            'market_cap': info.get('marketCap', 'N/A'),
            'pe_ratio': info.get('trailingPE', 'N/A'),
            'dividend_yield': info.get('dividendYield', 'N/A'),
            'fifty_two_week_high': info.get('fiftyTwoWeekHigh', 'N/A'),
            'fifty_two_week_low': info.get('fiftyTwoWeekLow', 'N/A')
        }
        
    except Exception as e:
        return {'error': f"Could not retrieve information for {symbol}: {str(e)}"}

import yfinance as yf
import pandas as pd
import time

def get_stock_data(symbol, start_date, end_date, retries=3, delay=2):
    for attempt in range(retries):
        try:
            print(f"Attempt {attempt+1}: Downloading {symbol} from {start_date} to {end_date}")
            df = yf.download(symbol, start=start_date, end=end_date)
            if df.empty:
                print("Empty DataFrame returned by yfinance.")
                raise ValueError("Received empty data from yfinance.")

            return df, None
        except Exception as e:
            print(f"Error downloading data: {e}")
            if attempt < retries - 1:
                print(f"Retrying in {delay} seconds...")
                time.sleep(delay)
            else:
                return None, f"Failed to fetch stock data for {symbol}: {str(e)}"


# For testing/debugging the functions directly
if __name__ == "__main__":
    # Test get_stock_info
    symbol = "AAPL"
    print(f"Testing get_stock_info for {symbol}")
    info = get_stock_info(symbol)
    print(info)
    
    # Test get_stock_data
    print(f"\nTesting get_stock_data for {symbol}")
    start_date = "2023-01-01"
    end_date = "2023-12-31"
    data, error = get_stock_data(symbol, start_date, end_date)
    if error:
        print(f"Error: {error}")
    else:
        print(f"Data shape: {data.shape}")
        print(data.head())