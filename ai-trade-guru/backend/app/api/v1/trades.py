from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional

from app.db.supabase_client import get_supabase

router = APIRouter()


class TradeCreate(BaseModel):
    user_id: str
    symbol: str
    entry_price: float
    exit_price: Optional[float] = None
    quantity: int
    trade_type: str  # "long" / "short"
    timestamp: str


@router.post("/")
def create_trade(trade: TradeCreate):
    supabase = get_supabase()
    result = supabase.table("trades").insert(trade.model_dump()).execute()
    return {"trade": result.data}


@router.get("/{user_id}")
def get_trades(user_id: str):
    supabase = get_supabase()
    result = supabase.table("trades").select("*").eq("user_id", user_id).execute()
    return {"trades": result.data}
