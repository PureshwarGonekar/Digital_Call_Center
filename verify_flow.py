import asyncio
from app.gateway.models import UnifiedMessage, ChannelType
from app.orchestrator.main import orchestrator

async def main():
    print("--- Starting Verification Flow ---")
    
    # 1. Simulate Billing Inquiry
    msg1 = UnifiedMessage(
        conversation_id="conv_1",
        user_id="user_123",
        channel=ChannelType.WEB,
        content="I have a question about the charge on my bill."
    )
    print(f"\n[Test 1] Processing: {msg1.content}")
    await orchestrator.process_conversation(msg1)
    
    # 2. Simulate Anger/Escalation
    msg2 = UnifiedMessage(
        conversation_id="conv_2",
        user_id="user_456",
        channel=ChannelType.VOICE,
        content="I am extremely angry! This service is terrible and I want to speak to a manager now!"
    )
    print(f"\n[Test 2] Processing: {msg2.content}")
    await orchestrator.process_conversation(msg2)
    
    print("\n--- Verification Complete ---")

if __name__ == "__main__":
    asyncio.run(main())
