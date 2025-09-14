from fastapi import APIRouter

router = APIRouter()

@router.post("/")
def take_action(action: str):
    return {"status": "action received", "action": action}
