from fastapi import APIRouter
from pydantic import BaseModel
from typing import List, Dict

router = APIRouter()

class MetricLog(BaseModel):
    metric_name: str
    value: float
    tags: Dict[str, str] = {}

@router.post("/metrics/log")
async def log_metric(metric: MetricLog):
    return {"status": "logged", "metric": metric.metric_name}

@router.get("/metrics/dashboard")
async def get_dashboard_data():
    # Mock data for dashboard
    return {
        "csat": 4.5,
        "resolution_time_avg": "2m 30s",
        "escalation_rate": "5%",
        "active_conversations": 12
    }
