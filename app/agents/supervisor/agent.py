from app.agents.base import BaseAgent, AgentResponse
from app.gateway.models import UnifiedMessage
from typing import Dict, Any
from app.agents.skills.agents import ComplianceAgent
from loguru import logger

class SupervisorAgent(BaseAgent):
    def __init__(self):
        super().__init__(name="SupervisorAgent")
        self.compliance_agent = ComplianceAgent()

    async def process(self, message: UnifiedMessage, context: Dict[str, Any] = {}) -> AgentResponse:
        draft_response = context.get("draft_response", "")
        logger.info(f"Supervisor reviewing: {draft_response}")
        
        # Check sentiment/compliance via ComplianceAgent
        compliance_response = await self.compliance_agent.process(message, context={"text": draft_response})
        
        if "FAIL" in compliance_response.content:
            logger.warning("Supervisor rejected response due to Compliance Failure.")
            return AgentResponse(content="I apologize, but I cannot send that response.", next_action="escalate")
        
        return AgentResponse(content=draft_response, next_action="respond")
