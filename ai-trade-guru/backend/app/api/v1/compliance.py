from fastapi import APIRouter

from app.services.compliance_filter import check_sebi_compliance

router = APIRouter()


@router.get("/{user_id}/check")
def compliance_check(user_id: str):
    result = check_sebi_compliance(user_id)
    return result
