"""Anthropic Claude API Model Integration"""

from typing import Optional, Dict, Any
from anthropic import Anthropic
from src.models.base import BaseModel, GenerationConfig
import logging

logger = logging.getLogger(__name__)


class ClaudeModel(BaseModel):
    """Anthropic Claude Model Integration"""

    def __init__(self, config: Dict[str, Any]):
        """
        Initialize Claude model.
        
        Args:
            config: Configuration dictionary with api_key and model settings
        """
        super().__init__(config)
        self.api_key = config.get("api_key")
        self.client = Anthropic(api_key=self.api_key)

    def generate(self, prompt: str, config: Optional[GenerationConfig] = None) -> str:
        """
        Generate content using Claude API.
        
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

            message = self.client.messages.create(
                model=self.model_name,
                max_tokens=config.max_tokens,
                messages=[
                    {
                        "role": "user",
                        "content": f"你是一个专业的小说创意写手。\n\n{prompt}"
                    }
                ],
                temperature=config.temperature,
            )

            content = message.content[0].text.strip()
            logger.info(f"Generated content with Claude - tokens used: {message.usage.output_tokens}")
            return content

        except Exception as e:
            logger.error(f"Claude API error: {str(e)}")
            raise

    def validate_credentials(self) -> bool:
        """
        Validate Claude API credentials.
        
        Returns:
            True if credentials are valid
        """
        try:
            if not self.api_key:
                logger.error("Claude API key not provided")
                return False

            if not self.api_key.startswith("sk-ant-"):
                logger.error("Invalid Claude API key format")
                return False

            logger.info("Claude credentials validated")
            return True

        except Exception as e:
            logger.error(f"Error validating Claude credentials: {str(e)}")
            return False
