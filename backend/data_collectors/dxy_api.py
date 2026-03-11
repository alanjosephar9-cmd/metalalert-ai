import yfinance as yf

def fetch_dxy_index():
    """
    Fetch the US Dollar Index (DXY) from Yahoo Finance (DX-Y.NYB).
    """
    try:
        dxy_ticker = yf.Ticker("DX-Y.NYB")
        price = dxy_ticker.fast_info['lastPrice']
        
        if not price:
            price = dxy_ticker.info.get('regularMarketPrice')
            
        if price:
            return round(float(price), 2)
        
        raise Exception("No DXY data returned from yfinance.")
    except Exception as e:
        print(f"Error fetching DXY from yfinance: {e}")
        raise Exception("Failed to fetch real DXY data via yfinance.")
