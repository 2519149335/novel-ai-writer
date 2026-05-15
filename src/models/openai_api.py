"""OpenAI API Model Integration"""

from typing import Optional, Dict, Any
import openai
from src.models.base import BaseModel, GenerationConfig
import logging

logger = logging.getLogger(__name__)


class OpenAIModel(BaseModel):
    """OpenAI GPT Model Integration"""

    def __init__(self, config: Dict[str, Any]):
        """
        Initialize OpenAI model.
        
        Args:
            config: Configuration dictionary with api_key and model settings
        """
        super().__init__(config)
        self.api_key = config.get("api_key")
        self.api_base = config.get("api_base", "https://api.openai.com/v1")
        
        # Set OpenAI API key
        openai.api_key = self.api_key
        if self.api_base != "https://api.openai.com/v1":
            openai.api_base = self.api_base

    def generate(self, prompt: str, config: Optional[GenerationConfig] = None) -> str:
        """
        Generate content using OpenAI API.
        
        Args:
            prompt: The input prompt
            config: Optional generation configuration
            
        Returns:
            Generated content
        """
        try:
            if config is None:
                config = GenerationConfig(
                    temperature=self.temperature,
                    max_tokens=self.max_tokens,
                )

            response = openai.ChatCompletion.create(
                model=self.model_name,
                messages=[
                    {"role": "system", "content": "你是一个专业的小说创意写手。"},
                    {"role": "user", "content": prompt}
                ],
                temperature=config.temperature,
                max_tokens=config.max_tokens,
                timeout=self.timeout,
            )

            content = response.choices[0].message.content.strip()
            logger.info(f"Generated content with OpenAI - tokens: {response.usage.total_tokens}")
            return content

        except Exception as e:
            logger.error(f"OpenAI API error: {str(e)}")
            raise

    def validate_credentials(self) -> bool:
        """
        Validate OpenAI API credentials.
        
        Returns:
            True if credentials are valid
        """
        try:
            if not self.api_key:
                logger.error("OpenAI API key not provided")
                return False

            # Simple validation by checking API key format
            if not self.api_key.startswith("sk-"):
                logger.error("Invalid OpenAI API key format")
                return False

            logger.info("OpenAI credentials validated")
            return True

        except Exception as e:
            logger.error(f"Error validating OpenAI credentials: {str(e)}")
            return False
