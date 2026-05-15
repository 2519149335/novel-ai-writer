"""Chapter Management System"""

from typing import List, Optional, Dict, Any
from datetime import datetime
import logging
from src.core.novel_generator import Chapter

logger = logging.getLogger(__name__)


class ChapterManager:
    """Manage chapters in a novel"""

    def __init__(self):
        """Initialize chapter manager"""
        self.chapters: Dict[int, Chapter] = {}
        self.current_chapter_index = 0

    def add_chapter(self, chapter: Chapter) -> None:
        """
        Add a chapter.
        
        Args:
            chapter: Chapter to add
        """
        self.chapters[chapter.number] = chapter
        logger.info(f"Added chapter {chapter.number}: {chapter.title}")

    def get_chapter(self, chapter_number: int) -> Optional[Chapter]:
        """
        Get a chapter by number.
        
        Args:
            chapter_number: Chapter number
            
        Returns:
            Chapter object or None if not found
        """
        return self.chapters.get(chapter_number)

    def list_chapters(self) -> List[Chapter]:
        """
        List all chapters in order.
        
        Returns:
            Sorted list of chapters
        """
        return sorted(self.chapters.values(), key=lambda c: c.number)

    def update_chapter(
        self,
        chapter_number: int,
        title: Optional[str] = None,
        content: Optional[str] = None,
        context: Optional[str] = None,
    ) -> Chapter:
        """
        Update chapter content.
        
        Args:
            chapter_number: Chapter number
            title: New title (optional)
            content: New content (optional)
            context: New context (optional)
            
        Returns:
            Updated Chapter object
        """
        chapter = self.chapters.get(chapter_number)
        if not chapter:
            raise ValueError(f"Chapter {chapter_number} not found")
        
        if title:
            chapter.title = title
        if content:
            chapter.content = content
            chapter.word_count = len(content.split())
        if context:
            chapter.context = context
        
        chapter.updated_at = datetime.now()
        logger.info(f"Updated chapter {chapter_number}")
        return chapter

    def delete_chapter(self, chapter_number: int) -> None:
        """
        Delete a chapter.
        
        Args:
            chapter_number: Chapter number to delete
        """
        if chapter_number in self.chapters:
            del self.chapters[chapter_number]
            logger.info(f"Deleted chapter {chapter_number}")
        else:
            raise ValueError(f"Chapter {chapter_number} not found")

    def get_chapter_summary(self, chapter_number: int) -> Dict[str, Any]:
        """
        Get chapter summary.
        
        Args:
            chapter_number: Chapter number
            
        Returns:
            Chapter summary
        """
        chapter = self.get_chapter(chapter_number)
        if not chapter:
            raise ValueError(f"Chapter {chapter_number} not found")
        
        return {
            "number": chapter.number,
            "title": chapter.title,
            "word_count": chapter.word_count,
            "preview": chapter.content[:200] + "...",
            "created_at": chapter.created_at.isoformat(),
            "updated_at": chapter.updated_at.isoformat(),
        }

    def get_all_chapters_content(self) -> str:
        """
        Get all chapters combined content.
        
        Returns:
            All chapters content concatenated
        """
        chapters = self.list_chapters()
        content = []
        
        for chapter in chapters:
            content.append(f"# {chapter.title}\n\n{chapter.content}")
        
        return "\n\n".join(content)
