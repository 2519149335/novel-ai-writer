"""Configuration Loader"""

import yaml
from typing import Dict, Any
from pathlib import Path
import logging

logger = logging.getLogger(__name__)


class ConfigLoader:
    """Load and manage configuration"""

    @staticmethod
    def load_yaml(filepath: str) -> Dict[str, Any]:
        """
        Load YAML configuration file.
        
        Args:
            filepath: Path to YAML file
            
        Returns:
            Configuration dictionary
        """
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                config = yaml.safe_load(f)
            logger.info(f"Configuration loaded from {filepath}")
            return config
        except FileNotFoundError:
            logger.error(f"Configuration file not found: {filepath}")
            raise
        except yaml.YAMLError as e:
            logger.error(f"Error parsing YAML: {str(e)}")
            raise

    @staticmethod
    def get_model_config(config: Dict[str, Any], model_name: str) -> Dict[str, Any]:
        """
        Get specific model configuration.
        
        Args:
            config: Configuration dictionary
            model_name: Name of the model
            
        Returns:
            Model configuration
        """
        models = config.get('models', {})
        if model_name not in models:
            raise ValueError(f"Model {model_name} not found in configuration")
        
        return models[model_name]

    @staticmethod
    def get_default_model(config: Dict[str, Any]) -> str:
        """
        Get default model name.
        
        Args:
            config: Configuration dictionary
            
        Returns:
            Default model name
        """
        return config.get('default_model', 'openai')
