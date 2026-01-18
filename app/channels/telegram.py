from loguru import logger
from app.gateway.models import IngestRequest, ChannelType
# import requests

class TelegramAdapter:
    def __init__(self, token: str):
        self.token = token
    
    async def webhook_handler(self, update: dict):
        """
        Receive update from Telegram Webhook, normalize, and send to Gateway.
        """
        user_id = str(update.get("message", {}).get("from", {}).get("id"))
        text = update.get("message", {}).get("text", "")
        
        logger.info(f"Telegram message received from {user_id}: {text}")
        
        # In a real app, this would call the Ingest API or function directly
        payload = IngestRequest(
            user_id=f"telegram_{user_id}",
            channel=ChannelType.TELEGRAM,
            content=text,
            metadata={"source": "telegram_webhook"}
        )
        
        # await ingest_conversation(payload)
        return {"status": "ok"}

    async def send_message(self, chat_id: str, text: str):
        logger.info(f"Sending Telegram message to {chat_id}: {text}")
        # requests.post(f"https://api.telegram.org/bot{self.token}/sendMessage", ...)
