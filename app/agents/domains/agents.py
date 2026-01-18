from app.agents.base import BaseAgent, AgentResponse
from app.gateway.models import UnifiedMessage
from typing import Dict, Any
from app.core.llm import llm_service

class BillingAgent(BaseAgent):
    def __init__(self):
        super().__init__(name="BillingAgent")

    async def process(self, message: UnifiedMessage, context: Dict[str, Any] = {}) -> AgentResponse:
        # Domain specific logic
        prompt = f"You are a Billing Agent. The customer asks: {message.content}. Answer them politely."
        response = llm_service.generate(prompt=prompt, context="Billing Support")
        return AgentResponse(content=response, next_action="supervisor_review")

class SupportAgent(BaseAgent):
    def __init__(self):
        super().__init__(name="SupportAgent")

    async def process(self, message: UnifiedMessage, context: Dict[str, Any] = {}) -> AgentResponse:
        prompt = f"You are a Technical Support Agent. The customer asks: {message.content}. Provide a helpful technical solution."
        response = llm_service.generate(prompt=prompt, context="Technical Support")
        return AgentResponse(content=response, next_action="supervisor_review")

class SalesAgent(BaseAgent):
    def __init__(self):
        super().__init__(name="SalesAgent")

    async def process(self, message: UnifiedMessage, context: Dict[str, Any] = {}) -> AgentResponse:
        prompt = f"You are a Sales Agent. The customer asks: {message.content}. Pitch our premium plan."
        response = llm_service.generate(prompt=prompt, context="Sales")
        return AgentResponse(content=response, next_action="supervisor_review")

class RetentionAgent(BaseAgent):
    def __init__(self):
        super().__init__(name="RetentionAgent")

    async def process(self, message: UnifiedMessage, context: Dict[str, Any] = {}) -> AgentResponse:
        prompt = f"You are a Retention Agent. The customer asking: {message.content}. Convince them to stay."
        response = llm_service.generate(prompt=prompt, context="Customer Retention")
        return AgentResponse(content=response, next_action="supervisor_review")
