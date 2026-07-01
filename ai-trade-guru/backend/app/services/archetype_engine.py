"""
Archetype classification engine.

TODO: Port the 12 trader archetype rules from the existing implementation here.
Each archetype should be a scoring function that takes trade history + behavioral
signals and returns a confidence score. The final classification picks the
highest-scoring archetype.

Archetypes (from existing system - fill in definitions):
1. Disposition-prone
2. Averager
3. Revenge trader
4. FOMO entrant
5. Overtrader
6. ... (fill in remaining 7)
"""

from app.db.supabase_client import get_supabase


def classify_trader(user_id: str) -> dict:
    supabase = get_supabase()
    trades = supabase.table("trades").select("*").eq("user_id", user_id).execute().data

    # TODO: replace with real scoring logic per archetype
    if not trades:
        return {"user_id": user_id, "archetype": "insufficient_data", "confidence": 0.0}

    return {"user_id": user_id, "archetype": "unclassified", "confidence": 0.0, "trade_count": len(trades)}
