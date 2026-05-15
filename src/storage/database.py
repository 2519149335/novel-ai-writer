"""Database Operations for Novel Storage"""

import json
import sqlite3
from typing import Dict, Any, List, Optional
from datetime import datetime
import logging

logger = logging.getLogger(__name__)


class NovelDatabase:
    """Handle novel storage and retrieval"""

    def __init__(self, db_path: str = "novels.db"):
        """
        Initialize database.
        
        Args:
            db_path: Path to SQLite database file
        """
        self.db_path = db_path
        self.init_database()

    def init_database(self) -> None:
        """
        Initialize database tables.
        """
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Create novels table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS novels (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                author TEXT NOT NULL,
                description TEXT,
                genre TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        # Create chapters table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS chapters (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                novel_id INTEGER NOT NULL,
                chapter_number INTEGER NOT NULL,
                title TEXT NOT NULL,
                content TEXT NOT NULL,
                context TEXT,
                word_count INTEGER,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (novel_id) REFERENCES novels (id)
            )
        """)
        
        # Create characters table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS characters (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                novel_id INTEGER NOT NULL,
                name TEXT NOT NULL,
                role TEXT,
                description TEXT,
                personality TEXT,
                background TEXT,
                appearance TEXT,
                relationships TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (novel_id) REFERENCES novels (id)
            )
        """)
        
        conn.commit()
        conn.close()
        logger.info("Database initialized")

    def save_novel(self, novel_data: Dict[str, Any]) -> int:
        """
        Save a novel to database.
        
        Args:
            novel_data: Novel data dictionary
            
        Returns:
            Novel ID
        """
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute("""
            INSERT INTO novels (title, author, description, genre)
            VALUES (?, ?, ?, ?)
        """, (
            novel_data.get("title"),
            novel_data.get("author"),
            novel_data.get("description"),
            novel_data.get("genre"),
        ))
        
        novel_id = cursor.lastrowid
        conn.commit()
        conn.close()
        
        logger.info(f"Novel saved with ID: {novel_id}")
        return novel_id

    def save_chapter(self, novel_id: int, chapter_data: Dict[str, Any]) -> int:
        """
        Save a chapter to database.
        
        Args:
            novel_id: ID of the novel
            chapter_data: Chapter data dictionary
            
        Returns:
            Chapter ID
        """
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute("""
            INSERT INTO chapters (novel_id, chapter_number, title, content, context, word_count)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            novel_id,
            chapter_data.get("number"),
            chapter_data.get("title"),
            chapter_data.get("content"),
            chapter_data.get("context"),
            chapter_data.get("word_count"),
        ))
        
        chapter_id = cursor.lastrowid
        conn.commit()
        conn.close()
        
        logger.info(f"Chapter saved with ID: {chapter_id}")
        return chapter_id

    def get_novel(self, novel_id: int) -> Optional[Dict[str, Any]]:
        """
        Retrieve a novel from database.
        
        Args:
            novel_id: ID of the novel
            
        Returns:
            Novel data dictionary or None if not found
        """
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        
        cursor.execute("SELECT * FROM novels WHERE id = ?", (novel_id,))
        row = cursor.fetchone()
        conn.close()
        
        if row:
            return dict(row)
        return None

    def get_chapters(self, novel_id: int) -> List[Dict[str, Any]]:
        """
        Retrieve all chapters for a novel.
        
        Args:
            novel_id: ID of the novel
            
        Returns:
            List of chapter data dictionaries
        """
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        
        cursor.execute(
            "SELECT * FROM chapters WHERE novel_id = ? ORDER BY chapter_number",
            (novel_id,)
        )
        rows = cursor.fetchall()
        conn.close()
        
        return [dict(row) for row in rows]

    def list_novels(self) -> List[Dict[str, Any]]:
        """
        List all novels.
        
        Returns:
            List of novel data dictionaries
        """
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        
        cursor.execute("SELECT * FROM novels ORDER BY created_at DESC")
        rows = cursor.fetchall()
        conn.close()
        
        return [dict(row) for row in rows]

    def export_to_json(self, novel_id: int, filepath: str) -> None:
        """
        Export novel to JSON file.
        
        Args:
            novel_id: ID of the novel
            filepath: Path to save the JSON file
        """
        novel = self.get_novel(novel_id)
        chapters = self.get_chapters(novel_id)
        
        data = {
            "novel": novel,
            "chapters": chapters,
        }
        
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        
        logger.info(f"Novel exported to JSON: {filepath}")
