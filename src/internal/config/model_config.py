import os
from typing import Dict, Any
from langchain.chat_models import init_chat_model

class ModelConfig:
    """Configuration utility for managing different LLM providers."""
    
    def __init__(self):
        self.provider = os.getenv("MODEL_PROVIDER", "ollama")
        self.ollama_base_url = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
        self.ollama_model = os.getenv("OLLAMA_MODEL", "llama3.2:1b")
        self.gemini_model = os.getenv("GEMINI_MODEL", "gemini-1.5-flash")
        self.temperature = float(os.getenv("MODEL_TEMPERATURE", "0.0"))
    
    def get_model_config(self) -> Dict[str, Any]:
        """Get configuration for the selected model provider."""
        if self.provider == "ollama":
            return {
                "model": self.ollama_model,
                "model_provider": "ollama",
                "base_url": self.ollama_base_url,
                "temperature": self.temperature,
            }
        elif self.provider == "gemini":
            return {
                "model": self.gemini_model,
                "model_provider": "google_genai",
                "temperature": self.temperature,
            }
        else:
            raise ValueError(f"Unsupported model provider: {self.provider}")
    
    def get_chat_model(self):
        """Initialize and return a chat model based on configuration."""
        config = self.get_model_config()
        return init_chat_model(**config)

# Global model configuration instance
model_config = ModelConfig()