"""Novel Generation Engine"""

from typing import Optional, Dict, Any, List
from dataclasses import dataclass
from datetime import datetime
import logging
from src.models.base import BaseModel
from src.core.prompt_builder import PromptBuilder

logger = logging.getLogger(__name__)


@dataclass
class Chapter:
    """Chapter data structure"""
    number: int
    title: str
    content: str
    context: str
    word_count: int
    created_at: datetime
    updated_at: datetime


@dataclass
class Novel:
    """Novel data structure"""
    title: str
    author: str
    description: str
    genre: str
    chapters: List[Chapter]
    created_at: datetime
    updated_at: datetime


class NovelGenerator:
    """Main novel generation engine"""

    def __init__(self, model: BaseModel):
        """
        Initialize the novel generator.
        
        Args:
            model: The AI model to use for generation
        """
        self.model = model
        self.prompt_builder = PromptBuilder()
        self.current_novel: Optional[Novel] = None
        self.generation_history: List[Dict[str, Any]] = []

    def create_novel(self, title: str, author: str, description: str, genre: str) -> Novel:
        """
        Create a new novel.
        
        Args:
            title: Novel title
            author: Author name
            description: Novel description
            genre: Novel genre
            
        Returns:
            New Novel object
        """
        now = datetime.now()
        self.current_novel = Novel(
            title=title,
            author=author,
            description=description,
            genre=genre,
            chapters=[],
            created_at=now,
            updated_at=now,
        )
        logger.info(f"Created new novel: {title}")
        return self.current_novel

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
            context: Context/plot information
            words: Target word count
            style: Optional writing style (e.g., "action-packed", "mysterious")
            
        Returns:
            Generated Chapter object
        """
        # Build prompt
        prompt = self.prompt_builder.build_chapter_prompt(
            novel_title=self.current_novel.title if self.current_novel else "Untitled",
            genre=self.current_novel.genre if self.current_novel else "fantasy",
            chapter_number=chapter_number,
            chapter_title=title,
            context=context,
            target_words=words,
            style=style,
        )

        logger.info(f"Generating chapter {chapter_number}: {title}")
        
        # Generate content
        content = self.model.generate(prompt)
        
        # Calculate word count
        word_count = len(content.split())
        
        # Create chapter
        now = datetime.now()
        chapter = Chapter(
            number=chapter_number,
            title=title,
            content=content,
            context=context,
            word_count=word_count,
            created_at=now,
            updated_at=now,
        )
        
        # Add to novel
        if self.current_novel:
            self.current_novel.chapters.append(chapter)
            self.current_novel.updated_at = now
        
        # Record in history
        self.generation_history.append({
            "timestamp": now,
            "chapter_number": chapter_number,
            "words_generated": word_count,
            "model": self.model.model_name,
        })
        
        logger.info(f"Chapter {chapter_number} generated - {word_count} words")
        return chapter

    def continue_chapter(
        self,
        chapter_number: int,
        additional_words: int = 500,
    ) -> str:
        """
        Continue an existing chapter.
        
        Args:
            chapter_number: Chapter number to continue
            additional_words: Additional words to generate
            
        Returns:
            Additional generated content
        """
        if not self.current_novel or chapter_number > len(self.current_novel.chapters):
            raise ValueError(f"Chapter {chapter_number} not found")
        
        chapter = self.current_novel.chapters[chapter_number - 1]
        
        # Build continuation prompt
        prompt = self.prompt_builder.build_continuation_prompt(
            chapter_content=chapter.content,
            context=chapter.context,
            target_words=additional_words,
        )
        
        logger.info(f"Continuing chapter {chapter_number}")
        
        # Generate continuation
        continuation = self.model.generate(prompt)
        
        # Append to chapter
        chapter.content += "\n\n" + continuation
        chapter.word_count += len(continuation.split())
        chapter.updated_at = datetime.now()
        
        logger.info(f"Chapter {chapter_number} continued - added {len(continuation.split())} words")
        return continuation

    def get_novel_summary(self) -> Dict[str, Any]:
        """
        Get current novel summary.
        
        Returns:
            Novel summary dictionary
        """
        if not self.current_novel:
            raise ValueError("No novel created yet")
        
        total_words = sum(ch.word_count for ch in self.current_novel.chapters)
        
        return {
            "title": self.current_novel.title,
            "author": self.current_novel.author,
            "description": self.current_novel.description,
            "genre": self.current_novel.genre,
            "chapters_count": len(self.current_novel.chapters),
            "total_words": total_words,
            "created_at": self.current_novel.created_at.isoformat(),
            "updated_at": self.current_novel.updated_at.isoformat(),
        }
