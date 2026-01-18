import requests
from app.core.config import settings
from loguru import logger
import json

class LLMService:
    def __init__(self):
        self.api_url = "https://api-inference.huggingface.co/models/mistralai/Mistral-7B-Instruct-v0.2"
        self.headers = {"Authorization": f"Bearer {settings.HUGGINGFACE_API_KEY}"}

    def generate(self, prompt: str, context: str = "") -> str:
        """
        Generate text using Hugging Face Free Inference API.
        """
        if settings.HUGGINGFACE_API_KEY == "your_hf_token_here":
            logger.warning("Hugging Face API Key is not set. Returning mock response.")
            return "This is a mock response because the API key is not configured."

        payload = {
            "inputs": f"[INST] {context}\n\n{prompt} [/INST]",
            "parameters": {"max_new_tokens": 250, "temperature": 0.7}
        }
        
        try:
            response = requests.post(self.api_url, headers=self.headers, json=payload)
            response.raise_for_status()
            result = response.json()
            if isinstance(result, list) and len(result) > 0:
                return result[0].get("generated_text", "").split("[/INST]")[-1].strip()
            return str(result)
        except Exception as e:
            logger.error(f"LLM Generation failed: {e}")
            return "I apologize, but I am having trouble processing your request right now."

llm_service = LLMService()
