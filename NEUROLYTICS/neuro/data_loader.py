import pandas as pd
import requests
from config import USE_MOCK, MOCK_FILE, FLIPKART_API_URL

def load_campaign_data() -> pd.DataFrame:
    """
    Loads campaign performance data from either CSV (mock) or Flipkart API.
    """
    if USE_MOCK:
        try:
            df = pd.read_csv(MOCK_FILE)
            print(f"[INFO] Loaded {len(df)} rows from {MOCK_FILE}")
            return df
        except FileNotFoundError:
            print(f"[ERROR] Mock file not found: {MOCK_FILE}")
            return pd.DataFrame()
    else:
        try:
            response = requests.get(FLIPKART_API_URL)
            response.raise_for_status()
            data = response.json()
            df = pd.DataFrame(data["campaigns"])  # depends on API structure
            print(f"[INFO] Loaded {len(df)} rows from Flipkart API")
            return df
        except Exception as e:
            print(f"[ERROR] API fetch failed: {e}")
            return pd.DataFrame()
