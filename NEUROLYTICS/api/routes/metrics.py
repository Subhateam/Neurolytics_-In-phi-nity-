from fastapi import APIRouter
from neuro.data_loader import load_campaign_data

router = APIRouter()

@router.get("/")
def get_metrics():
    df = load_campaign_data()  # 🚀 same call works for both mock & API
    if df.empty:
        return {"error": "No data found"}

    metrics = {
        "impressions": int(df["impressions"].sum()),
        "clicks": int(df["clicks"].sum()),
        "conversions": int(df["conversions"].sum()),
        "spend": float(df["spend"].sum()),
        "revenue": float(df["revenue"].sum()),
    }
    return metrics
