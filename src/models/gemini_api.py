"""Google Gemini API Model Integration"""

from typing import Optional, Dict, Any
import google.generativeai as genai
from src.models.base import BaseModel, GenerationConfig
import logging

logger = logging.getLogger(__name__)


class GeminiModel(BaseModel):
    """Google Gemini Model Integration"""

    def __init__(self, config: Dict[str, Any]):
        """
        Initialize Gemini model.
        
        Args:
            config: Configuration dictionary with api_key and model settings
        """
        super().__init__(config)
        self.api_key = config.get("api_key")
        genai.configure(api_key=self.api_key)
        self.model = genai.GenerativeModel(self.model_name)

    def generate(self, prompt: str, config: Optional[GenerationConfig] = None) -> str:
        """
        Generate content using Gemini API.
        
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

            generation_config = genai.types.GenerationConfig(
                temperature=config.temperature,
                max_output_tokens=config.max_tokens,
                top_p=config.top_p,
            )

            full_prompt = f"你是一个专业的小说创意写手。\n\n{prompt}"
            response = self.model.generate_content(
                full_prompt,
                generation_config=generation_config,
            )

            content = response.text.strip()
            logger.info(f"Generated content with Gemini")
            return content

        except Exception as e:
            logger.error(f"Gemini API error: {str(e)}")
            raise

    def validate_credentials(self) -> bool:
        """
        Validate Gemini API credentials.
        
        Returns:
            True if credentials are valid
        """
        try:
            if not self.api_key:
                logger.error("Gemini API key not provided")
                return False

            logger.info("Gemini credentials validated")
            return True

        except Exception as e:
            logger.error(f"Error validating Gemini credentials: {str(e)}")
            return False
