from fastapi import APIRouter
from app.services.reporting import get_analytics_summary

router = APIRouter(
    prefix="/api/v1/analytics",
    tags=["Analytics"]
)

@router.get("/summary")
def analytics_summary():
    """
    Real-time Pandas reporting endpoint.
    Retrieves total volume, average transaction size, and fraud rate per currency.
    """
    # We just call our reporting service and return the dictionary!
    return get_analytics_summary()