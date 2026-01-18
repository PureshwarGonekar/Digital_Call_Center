from app.gateway.models import UnifiedMessage, IngestResponse
from app.agents.primary.agent import PrimaryAgent
from loguru import logger
import asyncio

from app.agents.domains.agents import BillingAgent, SupportAgent, SalesAgent, RetentionAgent
from app.agents.supervisor.agent import SupervisorAgent
from app.agents.escalation.agent import EscalationAgent
from app.agents.skills.agents import ContextAgent

class Orchestrator:
    def __init__(self):
        self.primary_agent = PrimaryAgent()
        self.supervisor = SupervisorAgent()
        self.escalation = EscalationAgent()
        self.context_agent = ContextAgent()
        self.domains = {
            "billing": BillingAgent(),
            "support": SupportAgent(),
            "sales": SalesAgent(),
            "retention": RetentionAgent()
        }

    async def process_conversation(self, message: UnifiedMessage):
        """
        Main loop for handling a message.
        """
        logger.info(f"Orchestrator received: {message.id}")
        
        try:
            # 1. Fetch Context
            context_response = await self.context_agent.process(message)
            logger.info(f"Context Loaded: {context_response.content}")

            # 2. Primary Agent Decision
            response = await self.primary_agent.process(message, context={"history": context_response.content})
            logger.info(f"Primary Agent Response: {response}")
            
            final_content = response.content
            
            # 2. Domain Routing
            if response.next_action == "transfer":
                target = response.target_agent
                if target in self.domains:
                    logger.info(f"Transferring to {target}...")
                    domain_agent = self.domains[target]
                    domain_response = await domain_agent.process(message)
                    
                    # 3. Supervisor Review
                    if domain_response.next_action == "supervisor_review":
                        review_response = await self.supervisor.process(
                            message, 
                            context={"draft_response": domain_response.content}
                        )
                        
                        if review_response.next_action == "escalate":
                            escalation_response = await self.escalation.process(message)
                            final_content = escalation_response.content
                        else:
                            final_content = review_response.content
                    else:
                        final_content = domain_response.content
                else:
                    logger.error(f"Unknown domain agent: {target}")
            
            # 4. Final Response
            logger.success(f"FINAL RESPONSE TO USER: {final_content}")
            # Here we would send this back via an output adapter
                
        except Exception as e:
            logger.error(f"Error in orchestration: {e}")

orchestrator = Orchestrator()
