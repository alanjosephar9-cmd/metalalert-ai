import yfinance as yf

def fetch_oil_price():
    """
    Fetch WTI Crude Oil prices from Yahoo Finance (CL=F).
    """
    try:
        oil_ticker = yf.Ticker("CL=F")
        latest_val = oil_ticker.fast_info['lastPrice']
        
        if not latest_val:
            latest_val = oil_ticker.info.get('regularMarketPrice')
            
        if latest_val:
            return round(float(latest_val), 2)
            
        raise Exception("No oil data returned from yfinance.")
    except Exception as e:
        print(f"Error fetching Oil from yfinance: {e}")
        raise Exception("Failed to fetch real Oil prices via yfinance.")

