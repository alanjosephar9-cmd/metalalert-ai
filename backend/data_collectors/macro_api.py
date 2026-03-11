import os
import random
import requests
from dotenv import load_dotenv

load_dotenv()

FRED_API_KEY = os.getenv("FRED_API_KEY")

def fetch_macro_indicators():
    """
    Fetches latest US Interest Rates (e.g. Fed Funds Rate) and Inflation (CPI).
    Requires a valid FRED API Key.
    Returns: { "interest_rate": float, "inflation_cpi": float }
    """
    if not FRED_API_KEY or FRED_API_KEY == "your_fred_api_key_here":
        print("FRED_API_KEY not configured properly.")
        return {"interest_rate": 0.0, "inflation_cpi": 0.0}

    try:
        # Fetch Fed Funds Rate
        fed_url = f"https://api.stlouisfed.org/fred/series/observations?series_id=FEDFUNDS&api_key={FRED_API_KEY}&file_type=json&sort_order=desc&limit=1"
        fed_res_raw = requests.get(fed_url, timeout=10)
        if fed_res_raw.status_code == 200:
            fed_res = fed_res_raw.json()
            if 'observations' in fed_res and fed_res['observations']:
                val = fed_res['observations'][0]['value']
                interest_rate = float(val) if val != "." else 0.0
            else:
                interest_rate = 0.0
        else:
            print(f"FRED API Error (FEDFUNDS): {fed_res_raw.status_code}")
            interest_rate = 0.0

        # Fetch CPI
        cpi_url = f"https://api.stlouisfed.org/fred/series/observations?series_id=CPIAUCSL&api_key={FRED_API_KEY}&file_type=json&sort_order=desc&limit=1"
        cpi_res_raw = requests.get(cpi_url, timeout=10)
        if cpi_res_raw.status_code == 200:
            cpi_res = cpi_res_raw.json()
            if 'observations' in cpi_res and cpi_res['observations']:
                val = cpi_res['observations'][0]['value']
                inflation_cpi = float(val) if val != "." else 0.0
            else:
                inflation_cpi = 0.0
        else:
            print(f"FRED API Error (CPI): {cpi_res_raw.status_code}")
            inflation_cpi = 0.0

        return {
            "interest_rate": round(interest_rate, 2),
            "inflation_cpi": round(inflation_cpi, 2)
        }
    except Exception as e:
        print(f"Error fetching from FRED API: {e}")
        return {"interest_rate": 0.0, "inflation_cpi": 0.0}
