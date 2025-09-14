import pandas as pd

def preprocess_campaign_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Cleans and preprocesses campaign data.
    """
    if df.empty:
        print("[WARN] Empty DataFrame provided to preprocessing.")
        return df

    # Drop duplicates
    df = df.drop_duplicates()

    # Fill missing numeric values with 0
    numeric_cols = df.select_dtypes(include=['float64', 'int64']).columns
    df[numeric_cols] = df[numeric_cols].fillna(0)

    # Convert date columns
    if 'date' in df.columns:
        df['date'] = pd.to_datetime(df['date'], errors='coerce')

    # Feature engineering: CTR, CVR, ROAS
    if all(col in df.columns for col in ['clicks', 'impressions']):
        df['CTR'] = (df['clicks'] / df['impressions']).fillna(0)
    if all(col in df.columns for col in ['conversions', 'clicks']):
        df['CVR'] = (df['conversions'] / df['clicks']).fillna(0)
    if all(col in df.columns for col in ['revenue', 'spend']):
        df['ROAS'] = (df['revenue'] / df['spend']).fillna(0)

    print("[INFO] Preprocessing complete.")
    return df
