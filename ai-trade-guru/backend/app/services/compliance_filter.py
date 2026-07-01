"""
SEBI compliance filter.

TODO: Port existing SEBI compliance rules here - e.g. disclosure requirements,
advisory vs. execution boundary checks, any restricted-recommendation logic
for behavioral analytics output.
"""

from app.db.supabase_client import get_supabase


def check_sebi_compliance(user_id: str) -> dict:
    # TODO: implement real compliance checks
    return {"user_id": user_id, "compliant": True, "flags": []}
