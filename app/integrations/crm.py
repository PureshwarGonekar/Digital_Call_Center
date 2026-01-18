from typing import Dict, Any

class CRMAgent:
    def get_customer_profile(self, user_id: str) -> Dict[str, Any]:
        return {
            "user_id": user_id,
            "name": "John Doe",
            "tier": "Premium",
            "last_interaction": "2024-01-15"
        }

crm_client = CRMAgent()
