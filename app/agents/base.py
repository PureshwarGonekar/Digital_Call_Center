from pydantic import BaseModel
from typing import Dict, Any, Optional
from app.gateway.models import UnifiedMessage

class AgentResponse(BaseModel):
    content: str
    metadata: Dict[str, Any] = {}
    next_action: Optional[str] = None # e.g., "escalate", "respond", "transfer"
    target_agent: Optional[str] = None

class BaseAgent:
    def __init__(self, name: str):
        self.name = name

    async def process(self, message: UnifiedMessage, context: Dict[str, Any] = {}) -> AgentResponse:
        raise NotImplementedError("Agents must implement process method")
