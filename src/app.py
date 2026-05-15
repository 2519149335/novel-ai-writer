"""Main Application Entry Point"""

import logging
from typing import Optional, List
from pathlib import Path
from src.utils.logger import setup_logger
from src.utils.config_loader import ConfigLoader
from src.models import BaseModel, OpenAIModel, ClaudeModel, GeminiModel, MIMOModel
from src.core.novel_generator import NovelGenerator, Chapter, Novel
from src.core.chapter_manager import ChapterManager
from src.core.character_manager import CharacterManager, Character
from src.storage.database import NovelDatabase
from src.storage.export import NovelExporter

# Setup logger
logger = setup_logger(__name__)

# Model registry
MODEL_REGISTRY = {
    "openai": OpenAIModel,
    "claude": ClaudeModel,
    "gemini": GeminiModel,
    "mimo": MIMOModel,
}


class NovelWriter:
    """Main application class for novel writing"""

    def __init__(self, model: str = "openai", config_path: str = "config/models.yaml"):
        """
        Initialize Novel Writer.
        
        Args:
            model: Model name to use
            config_path: Path to configuration file
        """
        # Load configuration
        self.config = ConfigLoader.load_yaml(config_path)
        
        # Initialize model
        model_name = model or ConfigLoader.get_default_model(self.config)
        self.model = self._initialize_model(model_name)
        
        # Initialize components
        self.generator = NovelGenerator(self.model)
        self.chapter_manager = ChapterManager()
        self.character_manager = CharacterManager()
        self.database = NovelDatabase()
        self.exporter = NovelExporter()
        
        logger.info(f"Novel Writer initialized with model: {model_name}")

    def _initialize_model(self, model_name: str) -> BaseModel:
        """
        Initialize AI model based on name.
        
        Args:
            model_name: Name of the model
            
        Returns:
            Initialized model instance
        """
        if model_name not in MODEL_REGISTRY:
            raise ValueError(f"Unknown model: {model_name}")
        
        model_class = MODEL_REGISTRY[model_name]
        model_config = ConfigLoader.get_model_config(self.config, model_name)
        
        if not model_config.get("enabled", True):
            raise ValueError(f"Model {model_name} is not enabled in configuration")
        
        model = model_class(model_config)
        
        if not model.validate_credentials():
            raise ValueError(f"Invalid credentials for model: {model_name}")
        
        return model

    def create_novel(self, title: str, author: str, description: str, genre: str) -> Novel:
        """
        Create a new novel.
        
        Args:
            title: Novel title
            author: Author name
            description: Novel description
            genre: Novel genre
            
        Returns:
            Created Novel object
        """
        novel = self.generator.create_novel(title, author, description, genre)
        logger.info(f"Novel created: {title}")
        return novel

    def add_character(self, name: str, role: str, description: str, personality: str, background: str) -> Character:
        """
        Add a character to the novel.
        
        Args:
            name: Character name
            role: Character role
            description: Character description
            personality: Character personality
            background: Character background
            
        Returns:
            Created Character object
        """
        character = Character(
            name=name,
            role=role,
            description=description,
            personality=personality,
            background=background,
        )
        self.character_manager.add_character(character)
        logger.info(f"Character added: {name}")
        return character

    def generate_chapter(
        self,
        chapter_number: int,
        title: str,
        context: str,
        words: int = 1000,
        style: Optional[str] = None,
    ) -> Chapter:
        """
        Generate a new chapter.
        
        Args:
            chapter_number: Chapter number
            title: Chapter title
            context: Chapter context
            words: Target word count
            style: Writing style
            
        Returns:
            Generated Chapter object
        """
        chapter = self.generator.generate_chapter(
            chapter_number=chapter_number,
            title=title,
            context=context,
            words=words,
            style=style,
        )
        self.chapter_manager.add_chapter(chapter)
        logger.info(f"Chapter {chapter_number} generated")
        return chapter

    def continue_chapter(self, chapter_number: int, additional_words: int = 500) -> str:
        """
        Continue an existing chapter.
        
        Args:
            chapter_number: Chapter number to continue
            additional_words: Additional words to generate
            
        Returns:
            Additional generated content
        """
        continuation = self.generator.continue_chapter(chapter_number, additional_words)
        logger.info(f"Chapter {chapter_number} continued")
        return continuation

    def save_novel(self, filepath: str) -> None:
        """
        Save novel to database and JSON file.
        
        Args:
            filepath: Path to save the JSON file
        """
        if not self.generator.current_novel:
            raise ValueError("No novel to save")
        
        novel = self.generator.current_novel
        
        # Save to database
        novel_data = {
            "title": novel.title,
            "author": novel.author,
            "description": novel.description,
            "genre": novel.genre,
        }
        novel_id = self.database.save_novel(novel_data)
        
        # Save chapters
        for chapter in novel.chapters:
            chapter_data = {
                "number": chapter.number,
                "title": chapter.title,
                "content": chapter.content,
                "context": chapter.context,
                "word_count": chapter.word_count,
            }
            self.database.save_chapter(novel_id, chapter_data)
        
        # Export to JSON
        self.database.export_to_json(novel_id, filepath)
        logger.info(f"Novel saved to {filepath}")

    def export_novel(
        self,
        filepath: str,
        format: str = "txt",
    ) -> None:
        """
        Export novel to specified format.
        
        Args:
            filepath: Output file path
            format: Export format (txt, md, json, html, pdf, epub)
        """
        if not self.generator.current_novel:
            raise ValueError("No novel to export")
        
        novel = self.generator.current_novel
        
        novel_data = {
            "title": novel.title,
            "author": novel.author,
            "description": novel.description,
            "genre": novel.genre,
        }
        
        chapters_data = [
            {
                "chapter_number": ch.number,
                "title": ch.title,
                "content": ch.content,
            }
            for ch in novel.chapters
        ]
        
        self.exporter.export(novel_data, chapters_data, filepath, format)
        logger.info(f"Novel exported to {filepath} in {format} format")

    def get_novel_summary(self) -> dict:
        """
        Get current novel summary.
        
        Returns:
            Novel summary dictionary
        """
        return self.generator.get_novel_summary()
