from typing import Dict, Any

class TicketingAgent:
    def create_ticket(self, user_id: str, issue: str, priority: str = "Normal") -> str:
        # Mock ticket creation
        ticket_id = f"TICKET-{user_id[-4:]}-001"
        return ticket_id

    def get_ticket_status(self, ticket_id: str) -> str:
        return "Open"

ticketing_client = TicketingAgent()
