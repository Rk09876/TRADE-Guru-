from fastapi import APIRouter

from app.services.archetype_engine import classify_trader

router = APIRouter()


@router.get("/{user_id}")
def get_archetype(user_id: str):
    result = classify_trader(user_id)
    return result
