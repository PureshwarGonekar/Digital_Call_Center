from pydantic import BaseModel, Field
from typing import Optional, Dict, Any, List
from enum import Enum
from datetime import datetime
import uuid

class ChannelType(str, Enum):
    WEB = "web"
    TELEGRAM = "telegram"
    EMAIL = "email"
    VOICE = "voice"

class UnifiedMessage(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    conversation_id: str
    user_id: str
    channel: ChannelType
    content: str
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    metadata: Dict[str, Any] = {}

class IngestRequest(BaseModel):
    """
    Standard ingestion format. 
    Channels might need adapters to convert their specific webhook payloads to this,
    OR this endpoint handles the raw input and normalizes it.
    For simplicity and strict requirements, we assume the adapters (or the client) 
    send this format, OR we implement logic to detect/handle raw channel data here.
    Given "All channels MUST send data here", we should support a flexible input 
    that we normalize.
    """
    conversation_id: Optional[str] = None
    user_id: str
    channel: ChannelType
    content: str
    metadata: Optional[Dict[str, Any]] = {}

class IngestResponse(BaseModel):
    status: str
    conversation_id: str
    response_content: Optional[str] = None
