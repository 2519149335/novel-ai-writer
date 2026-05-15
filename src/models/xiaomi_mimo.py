"""Xiaomi MIMO Model Integration"""

from typing import Optional, Dict, Any
import requests
import json
from src.models.base import BaseModel, GenerationConfig
import logging

logger = logging.getLogger(__name__)


class MIMOModel(BaseModel):
    """Xiaomi MIMO Model Integration"""

    def __init__(self, config: Dict[str, Any]):
        """
        Initialize MIMO model.
        
        Args:
            config: Configuration dictionary with api_key, api_secret, and api_base
        """
        super().__init__(config)
        self.api_key = config.get("api_key")
        self.api_secret = config.get("api_secret")
        self.api_base = config.get("api_base", "https://api.mimo.xiaomi.com/v1")
        self.session = requests.Session()
        self._setup_auth()

    def _setup_auth(self):
        """
        Setup authentication headers.
        """
        # Set default headers
        self.session.headers.update({
            "Content-Type": "application/json",
        })
        
        # Add authentication if api_secret is provided
        if self.api_secret:
            import hashlib
            import time
            timestamp = str(int(time.time() * 1000))
            # Construct signature (adjust based on MIMO API requirements)
            message = f"{self.api_key}{timestamp}"
            signature = hashlib.sha256(f"{message}{self.api_secret}".encode()).hexdigest()
            self.session.headers.update({
                "X-Mimo-Key": self.api_key,
                "X-Mimo-Timestamp": timestamp,
                "X-Mimo-Signature": signature,
            })
        else:
            # Simple API key authentication
            self.session.headers.update({
                "Authorization": f"Bearer {self.api_key}",
            })

    def generate(self, prompt: str, config: Optional[GenerationConfig] = None) -> str:
        """
        Generate content using MIMO API.
        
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

            # Construct MIMO API request
            # Note: Adjust payload structure based on actual MIMO API documentation
            payload = {
                "model": self.model_name,
                "messages": [
                    {
                        "role": "system",
                        "content": "你是一个专业的小说创意写手。"
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                "temperature": config.temperature,
                "max_tokens": config.max_tokens,
            }

            # Send request to MIMO API
            url = f"{self.api_base}/chat/completions"
            response = self.session.post(
                url,
                json=payload,
                timeout=self.timeout,
            )

            response.raise_for_status()
            result = response.json()

            # Extract content from response
            # Adjust based on actual MIMO API response format
            if "choices" in result and len(result["choices"]) > 0:
                content = result["choices"][0].get("message", {}).get("content", "").strip()
            else:
                content = result.get("content", "").strip()

            logger.info(f"Generated content with MIMO")
            return content

        except requests.exceptions.RequestException as e:
            logger.error(f"MIMO API request error: {str(e)}")
            raise
        except json.JSONDecodeError as e:
            logger.error(f"Error parsing MIMO API response: {str(e)}")
            raise
        except Exception as e:
            logger.error(f"MIMO API error: {str(e)}")
            raise

    def validate_credentials(self) -> bool:
        """
        Validate MIMO API credentials.
        
        Returns:
            True if credentials are valid
        """
        try:
            if not self.api_key:
                logger.error("MIMO API key not provided")
                return False

            # Test connection to MIMO API
            test_url = f"{self.api_base}/models"
            response = self.session.get(test_url, timeout=5)
            
            if response.status_code == 200:
                logger.info("MIMO credentials validated")
                return True
            else:
                logger.error(f"MIMO API returned status code: {response.status_code}")
                return False

        except requests.exceptions.RequestException as e:
            logger.error(f"Error validating MIMO credentials: {str(e)}")
            return False
        except Exception as e:
            logger.error(f"Unexpected error validating MIMO credentials: {str(e)}")
            return False
