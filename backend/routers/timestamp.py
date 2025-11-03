from fastapi import APIRouter, Depends
from datetime import datetime
from backend.services.core.timestamp_service import TimestampService, timestamp_service

router = APIRouter()

def get_timestamp_service():
    return timestamp_service

@router.get("/timestamp")
def get_server_time(ts_service: TimestampService = Depends(get_timestamp_service)):
    return {"server_time": ts_service.get_current_time()}

@router.get("/timestamp", response_model=str)
def get_current_timestamp(
    ts_service: TimestampService = Depends(lambda: timestamp_service),
) -> str:
    """
    Returns the current server time in ISO 8601 format.
    """
    current_time = ts_service.get_current_time()
    return current_time.isoformat()
