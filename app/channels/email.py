from loguru import logger
from app.gateway.models import IngestRequest, ChannelType

class EmailAdapter:
    async def poll_emails(self):
        """
        Poll IMAP for new emails.
        """
        logger.info("Polling for new emails...")
        # Mock finding an email
        email_content = "Help, my bill is too high!"
        sender = "alice@example.com"
        
        payload = IngestRequest(
            user_id=sender,
            channel=ChannelType.EMAIL,
            content=email_content,
            metadata={"subject": "Billing Issue"}
        )
        
        logger.info(f"Email processed from {sender}")
        # await ingest_conversation(payload)
