"""
RQ background jobs.

Run worker with: rq worker --url $REDIS_URL
"""

from app.services.archetype_engine import classify_trader
from app.services.behavioral_analysis import generate_behavioral_insight
from app.db.supabase_client import get_supabase


def process_trader_analysis(user_id: str):
    """Full pipeline: classify archetype -> generate insight -> store result."""
    archetype_result = classify_trader(user_id)
    insight = generate_behavioral_insight(
        archetype_result["archetype"], archetype_result
    )

    supabase = get_supabase()
    supabase.table("insights").insert(
        {
            "user_id": user_id,
            "archetype": archetype_result["archetype"],
            "insight": insight,
        }
    ).execute()

    return {"user_id": user_id, "insight": insight}
