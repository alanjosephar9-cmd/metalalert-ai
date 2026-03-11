import yfinance as yf
import datetime

def fetch_gold_silver_prices():
    """
    Fetch Gold (GC=F) and Silver (SI=F) prices from Yahoo Finance via yfinance.
    Prices are per Troy Ounce. Converted to 8g Sovereign.
    """
    try:
        gold_ticker = yf.Ticker("GC=F")
        silver_ticker = yf.Ticker("SI=F")
        
        gold_price_oz = gold_ticker.fast_info['lastPrice']
        silver_price_oz = silver_ticker.fast_info['lastPrice']
        
        if not gold_price_oz or not silver_price_oz:
            gold_price_oz = gold_ticker.info.get('regularMarketPrice')
            silver_price_oz = silver_ticker.info.get('regularMarketPrice')

        if not gold_price_oz or not silver_price_oz:
            raise Exception("yfinance returned empty price data for Gold/Silver.")
            
        # 1 Troy Ounce = 31.1034768 grams. 1 Sovereign = 8 grams.
        grams_per_ounce = 31.1034768
        grams_per_sovereign = 8.0
        
        gold_price_sovereign = (gold_price_oz / grams_per_ounce) * grams_per_sovereign
        silver_price_sovereign = (silver_price_oz / grams_per_ounce) * grams_per_sovereign
        
        return {
            "gold": round(gold_price_sovereign, 2),
            "silver": round(silver_price_sovereign, 2)
        }
    except Exception as e:
        print(f"Error fetching Gold/Silver from yfinance: {e}")
        raise e

