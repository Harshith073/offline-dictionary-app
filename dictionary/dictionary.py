"""
Core dictionary class providing high-level interface for dictionary operations.
"""

from typing import List, Dict, Optional
from datetime import datetime
from .database import DatabaseManager


class OfflineDictionary:
    """Main dictionary class providing search, bookmarks, and word management."""

    def __init__(self, db_path: str = "dictionary.db"):
        """
        Initialize the offline dictionary.

        Args:
            db_path: Path to the SQLite database file
        """
        self.db_manager = DatabaseManager(db_path)

    def initialize(self):
        """Initialize the database with required tables."""
        with self.db_manager as db:
            db.initialize_database()

    def search(self, word: str) -> Optional[Dict]:
        """
        Search for a word in the dictionary.

        Args:
            word: The word to search for

        Returns:
            Dictionary with word information or None if not found
        """
        with self.db_manager as db:
            return db.search_word(word)

    def find_words(self, pattern: str, limit: int = 10) -> List[str]:
        """
        Find words matching a pattern.

        Args:
            pattern: Search pattern
            limit: Maximum number of results

        Returns:
            List of matching words
        """
        with self.db_manager as db:
            return db.search_words_fuzzy(pattern, limit)

    def add_word(self, word: str, definition: str, pronunciation: str = None,
                 part_of_speech: str = None, example: str = None,
                 etymology: str = None, synonyms: List[str] = None,
                 antonyms: List[str] = None) -> int:
        """
        Add a new word to the main dictionary.

        Args:
            word: The word to add
            definition: Word definition
            pronunciation: Phonetic pronunciation
            part_of_speech: Part of speech
            example: Usage example
            etymology: Word origin
            synonyms: List of synonyms
            antonyms: List of antonyms

        Returns:
            The ID of the added word
        """
        with self.db_manager as db:
            word_id = db.add_word(word, definition, pronunciation,
                                 part_of_speech, example, etymology)

            if synonyms:
                db.add_synonyms(word_id, synonyms)

            if antonyms:
                db.add_antonyms(word_id, antonyms)

            return word_id

    def add_custom_word(self, word: str, definition: str,
                       pronunciation: str = None,
                       part_of_speech: str = None) -> int:
        """
        Add a custom word defined by the user.

        Args:
            word: The word to add
            definition: Word definition
            pronunciation: Phonetic pronunciation
            part_of_speech: Part of speech

        Returns:
            The ID of the added word
        """
        with self.db_manager as db:
            return db.add_custom_word(word, definition, pronunciation,
                                     part_of_speech)

    def add_bookmark(self, word: str) -> bool:
        """
        Bookmark a word for quick access.

        Args:
            word: Word to bookmark

        Returns:
            True if bookmarked successfully, False if already exists
        """
        with self.db_manager as db:
            return db.add_bookmark(word)

    def remove_bookmark(self, word: str) -> bool:
        """
        Remove a bookmark.

        Args:
            word: Word to remove from bookmarks

        Returns:
            True if removed successfully, False if not found
        """
        with self.db_manager as db:
            return db.remove_bookmark(word)

    def get_bookmarks(self) -> List[str]:
        """
        Get all bookmarked words.

        Returns:
            List of bookmarked words
        """
        with self.db_manager as db:
            return db.get_bookmarks()

    def is_bookmarked(self, word: str) -> bool:
        """
        Check if a word is bookmarked.

        Args:
            word: Word to check

        Returns:
            True if bookmarked, False otherwise
        """
        with self.db_manager as db:
            return db.is_bookmarked(word)

    def get_word_of_day(self, date: str = None) -> Optional[Dict]:
        """
        Get the word of the day.

        Args:
            date: Optional date in YYYY-MM-DD format (defaults to today)

        Returns:
            Dictionary with word information or None
        """
        with self.db_manager as db:
            word = db.get_word_of_day(date)
            if word:
                return db.search_word(word)

            # If no word of day set, pick a random one and set it
            if date is None or date == datetime.now().strftime('%Y-%m-%d'):
                random_word = db.get_random_word()
                if random_word:
                    db.set_word_of_day(random_word, date)
                    return db.search_word(random_word)

            return None

    def get_statistics(self) -> Dict:
        """
        Get dictionary statistics.

        Returns:
            Dictionary containing statistics
        """
        with self.db_manager as db:
            main_count, custom_count = db.get_word_count()
            bookmarks = len(db.get_bookmarks())

            return {
                'total_words': main_count + custom_count,
                'dictionary_words': main_count,
                'custom_words': custom_count,
                'bookmarks': bookmarks
            }

    def format_word_info(self, word_info: Dict) -> str:
        """
        Format word information for display.

        Args:
            word_info: Dictionary containing word information

        Returns:
            Formatted string
        """
        lines = []
        lines.append(f"\n{'='*60}")
        lines.append(f"WORD: {word_info['word'].upper()}")
        lines.append(f"{'='*60}")

        if word_info.get('pronunciation'):
            lines.append(f"Pronunciation: {word_info['pronunciation']}")

        if word_info.get('part_of_speech'):
            lines.append(f"Part of Speech: {word_info['part_of_speech']}")

        lines.append(f"\nDefinition:")
        lines.append(f"  {word_info['definition']}")

        if word_info.get('example'):
            lines.append(f"\nExample:")
            lines.append(f"  {word_info['example']}")

        if word_info.get('etymology'):
            lines.append(f"\nEtymology:")
            lines.append(f"  {word_info['etymology']}")

        if word_info.get('synonyms'):
            lines.append(f"\nSynonyms:")
            lines.append(f"  {', '.join(word_info['synonyms'])}")

        if word_info.get('antonyms'):
            lines.append(f"\nAntonyms:")
            lines.append(f"  {', '.join(word_info['antonyms'])}")

        if 'source' in word_info and word_info['source'] == 'custom':
            lines.append(f"\n[Custom Word]")

        lines.append(f"{'='*60}\n")

        return '\n'.join(lines)
