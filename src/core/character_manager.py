"""Character Management System"""

from typing import Dict, List, Optional, Any
from dataclasses import dataclass, asdict
from datetime import datetime
import logging

logger = logging.getLogger(__name__)


@dataclass
class Character:
    """Character data structure"""
    name: str
    role: str  # protagonist, antagonist, supporting, etc.
    description: str
    personality: str
    background: str
    appearance: Optional[str] = None
    relationships: Optional[Dict[str, str]] = None  # character_name -> relationship
    created_at: datetime = None
    updated_at: datetime = None

    def __post_init__(self):
        if self.created_at is None:
            self.created_at = datetime.now()
        if self.updated_at is None:
            self.updated_at = datetime.now()
        if self.relationships is None:
            self.relationships = {}


class CharacterManager:
    """Manage characters in a novel"""

    def __init__(self):
        """Initialize character manager"""
        self.characters: Dict[str, Character] = {}

    def add_character(self, character: Character) -> None:
        """
        Add a character.
        
        Args:
            character: Character to add
        """
        self.characters[character.name] = character
        logger.info(f"Added character: {character.name} ({character.role})")

    def get_character(self, name: str) -> Optional[Character]:
        """
        Get a character by name.
        
        Args:
            name: Character name
            
        Returns:
            Character object or None if not found
        """
        return self.characters.get(name)

    def list_characters(self, role: Optional[str] = None) -> List[Character]:
        """
        List characters, optionally filtered by role.
        
        Args:
            role: Optional role filter
            
        Returns:
            List of characters
        """
        characters = list(self.characters.values())
        if role:
            characters = [c for c in characters if c.role == role]
        return characters

    def update_character(
        self,
        name: str,
        **kwargs
    ) -> Character:
        """
        Update character information.
        
        Args:
            name: Character name
            **kwargs: Fields to update
            
        Returns:
            Updated Character object
        """
        character = self.characters.get(name)
        if not character:
            raise ValueError(f"Character {name} not found")
        
        for key, value in kwargs.items():
            if hasattr(character, key) and key not in ['created_at', 'name']:
                setattr(character, key, value)
        
        character.updated_at = datetime.now()
        logger.info(f"Updated character: {name}")
        return character

    def delete_character(self, name: str) -> None:
        """
        Delete a character.
        
        Args:
            name: Character name
        """
        if name in self.characters:
            del self.characters[name]
            logger.info(f"Deleted character: {name}")
        else:
            raise ValueError(f"Character {name} not found")

    def add_relationship(self, character1: str, character2: str, relationship: str) -> None:
        """
        Add a relationship between two characters.
        
        Args:
            character1: First character name
            character2: Second character name
            relationship: Description of relationship
        """
        char1 = self.characters.get(character1)
        char2 = self.characters.get(character2)
        
        if not char1 or not char2:
            raise ValueError("One or both characters not found")
        
        char1.relationships[character2] = relationship
        logger.info(f"Added relationship: {character1} -> {character2} ({relationship})")

    def get_character_summary(self, name: str) -> Dict[str, Any]:
        """
        Get character summary.
        
        Args:
            name: Character name
            
        Returns:
            Character summary dictionary
        """
        character = self.get_character(name)
        if not character:
            raise ValueError(f"Character {name} not found")
        
        return {
            "name": character.name,
            "role": character.role,
            "description": character.description,
            "personality": character.personality,
            "background": character.background,
            "appearance": character.appearance,
            "relationships": character.relationships,
            "created_at": character.created_at.isoformat(),
            "updated_at": character.updated_at.isoformat(),
        }

    def get_all_characters_summary(self) -> List[Dict[str, Any]]:
        """
        Get all characters summary.
        
        Returns:
            List of character summaries
        """
        return [self.get_character_summary(name) for name in self.characters.keys()]
