from fastapi import APIRouter

router = APIRouter()

@router.get("/")
def get_recommendations():
    return {"recommendation": "Increase bid by 10%"}
