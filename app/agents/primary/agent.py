from app.agents.base import BaseAgent, AgentResponse
from app.gateway.models import UnifiedMessage
from app.core.llm import llm_service
from typing import Dict, Any
from loguru import logger

class PrimaryAgent(BaseAgent):
    def __init__(self):
        super().__init__(name="PrimaryAgent")

    async def process(self, message: UnifiedMessage, context: Dict[str, Any] = {}) -> AgentResponse:
        logger.info(f"Primary Agent processing message: {message.content}")
        
        # 1. Intent Detection (Simplified for now, can use LLM)
        intent_prompt = f"Analyze the intent of this customer message. Return one word from: BILLING, TECHNICAL, SALES, RETENTION, OTHER. Message: {message.content}"
        intent = llm_service.generate(prompt=intent_prompt, context="You are a classifier.").upper()
        
        logger.info(f"Detected intent: {intent}")

        # 2. Routing Logic
        if "BILLING" in intent:
            return AgentResponse(content="Routing to billing...", next_action="transfer", target_agent="billing")
        elif "TECHNICAL" in intent:
            return AgentResponse(content="Routing to support...", next_action="transfer", target_agent="support")
        elif "SALES" in intent:
            return AgentResponse(content="Routing to sales...", next_action="transfer", target_agent="sales")
        elif "RETENTION" in intent:
            return AgentResponse(content="Routing to retention...", next_action="transfer", target_agent="retention")
        else:
             # Fallback general response
             response_text = llm_service.generate(prompt=message.content, context="You are a helpful customer service AI.")
             return AgentResponse(content=response_text, next_action="respond")
