from fastapi import APIRouter, HTTPException, BackgroundTasks
from app.gateway.models import IngestRequest, IngestResponse, UnifiedMessage, ChannelType
from app.core.config import settings
import uuid
from loguru import logger

router = APIRouter()

from app.orchestrator.main import orchestrator

async def process_conversation_task(message: UnifiedMessage):
    """
    Background task to hand off the message to the Orchestrator.
    """
    logger.info(f"Processing message {message.id} for conversation {message.conversation_id}")
    await orchestrator.process_conversation(message)

@router.post("/conversation/ingest", response_model=IngestResponse)
async def ingest_conversation(request: IngestRequest, background_tasks: BackgroundTasks):
    """
    Mandatory Unified Entry API.
    Normalizes all channels into a single format.
    """
    conversation_id = request.conversation_id or str(uuid.uuid4())
    
    # Normalization Logic
    normalized_message = UnifiedMessage(
        conversation_id=conversation_id,
        user_id=request.user_id,
        channel=request.channel,
        content=request.content,
        metadata=request.metadata or {}
    )

    logger.info(f"Ingested message from {request.channel}: {conversation_id}")
    
    # Hand off to Orchestrator (Async) or Sync depending on channel. 
    # For now, we'll verify the flow by just logging.
    background_tasks.add_task(process_conversation_task, normalized_message)

    return IngestResponse(
        status="processing",
        conversation_id=conversation_id,
        response_content="Message received and queued." 
    )
