from typing import Dict, Any

class ERPAgent:
    def get_order_status(self, order_id: str) -> str:
        return "Shipped"

    def check_inventory(self, product_id: str) -> int:
        return 50

erp_client = ERPAgent()
