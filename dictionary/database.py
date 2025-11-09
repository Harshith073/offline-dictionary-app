"""
Database module for the offline dictionary application.
Handles SQLite database creation, initialization, and operations.
"""

import sqlite3
import os
from datetime import datetime
from typing import List, Dict, Optional, Tuple


class DatabaseManager:
    """Manages all database operations for the dictionary application."""

    def __init__(self, db_path: str = "dictionary.db"):
        """
        Initialize the database manager.

        Args:
            db_path: Path to the SQLite database file
        """
        self.db_path = db_path
        self.conn = None

    def connect(self):
        """Establish connection to the database."""
        self.conn = sqlite3.connect(self.db_path)
        self.conn.row_factory = sqlite3.Row  # Enable column access by name
        return self.conn

    def close(self):
        """Close the database connection."""
        if self.conn:
            self.conn.close()
            self.conn = None

    def __enter__(self):
        """Context manager entry."""
        self.connect()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit."""
        self.close()

    def initialize_database(self):
        """Create all necessary tables for the dictionary application."""
        cursor = self.conn.cursor()

        # Words table - main dictionary entries
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS words (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                word TEXT NOT NULL UNIQUE COLLATE NOCASE,
                definition TEXT NOT NULL,
                pronunciation TEXT,
                part_of_speech TEXT,
                example TEXT,
                etymology TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # Create index for faster word lookups
        cursor.execute("""
            CREATE INDEX IF NOT EXISTS idx_word ON words(word COLLATE NOCASE)
        """)

        # Synonyms table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS synonyms (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                word_id INTEGER NOT NULL,
                synonym TEXT NOT NULL,
                FOREIGN KEY (word_id) REFERENCES words(id) ON DELETE CASCADE
            )
        """)

        cursor.execute("""
            CREATE INDEX IF NOT EXISTS idx_synonym_word_id ON synonyms(word_id)
        """)

        # Antonyms table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS antonyms (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                word_id INTEGER NOT NULL,
                antonym TEXT NOT NULL,
                FOREIGN KEY (word_id) REFERENCES words(id) ON DELETE CASCADE
            )
        """)

        cursor.execute("""
            CREATE INDEX IF NOT EXISTS idx_antonym_word_id ON antonyms(word_id)
        """)

        # Bookmarks table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS bookmarks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                word TEXT NOT NULL UNIQUE COLLATE NOCASE,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # Custom words table - user-added words
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS custom_words (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                word TEXT NOT NULL UNIQUE COLLATE NOCASE,
                definition TEXT NOT NULL,
                pronunciation TEXT,
                part_of_speech TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # Word of the day tracking
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS word_of_day (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                word TEXT NOT NULL,
                date DATE NOT NULL UNIQUE,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        cursor.execute("""
            CREATE INDEX IF NOT EXISTS idx_wotd_date ON word_of_day(date)
        """)

        self.conn.commit()

    def add_word(self, word: str, definition: str, pronunciation: str = None,
                 part_of_speech: str = None, example: str = None,
                 etymology: str = None) -> int:
        """
        Add a new word to the dictionary.

        Args:
            word: The word to add
            definition: Word definition
            pronunciation: Phonetic pronunciation
            part_of_speech: Part of speech (noun, verb, etc.)
            example: Usage example
            etymology: Word origin/etymology

        Returns:
            The ID of the inserted word
        """
        cursor = self.conn.cursor()
        cursor.execute("""
            INSERT INTO words (word, definition, pronunciation, part_of_speech, example, etymology)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (word, definition, pronunciation, part_of_speech, example, etymology))
        self.conn.commit()
        return cursor.lastrowid

    def add_synonyms(self, word_id: int, synonyms: List[str]):
        """Add synonyms for a word."""
        cursor = self.conn.cursor()
        for synonym in synonyms:
            cursor.execute("""
                INSERT INTO synonyms (word_id, synonym)
                VALUES (?, ?)
            """, (word_id, synonym))
        self.conn.commit()

    def add_antonyms(self, word_id: int, antonyms: List[str]):
        """Add antonyms for a word."""
        cursor = self.conn.cursor()
        for antonym in antonyms:
            cursor.execute("""
                INSERT INTO antonyms (word_id, antonym)
                VALUES (?, ?)
            """, (word_id, antonym))
        self.conn.commit()

    def search_word(self, word: str) -> Optional[Dict]:
        """
        Search for a word in the dictionary.

        Args:
            word: The word to search for

        Returns:
            Dictionary containing word information or None if not found
        """
        cursor = self.conn.cursor()

        # First check main dictionary
        cursor.execute("""
            SELECT * FROM words WHERE word = ? COLLATE NOCASE
        """, (word,))

        row = cursor.fetchone()
        if not row:
            # Check custom words
            cursor.execute("""
                SELECT *, 'custom' as source FROM custom_words
                WHERE word = ? COLLATE NOCASE
            """, (word,))
            row = cursor.fetchone()

        if not row:
            return None

        word_dict = dict(row)

        # Get synonyms
        if 'source' not in word_dict:  # Only for main dictionary
            word_id = word_dict['id']
            cursor.execute("""
                SELECT synonym FROM synonyms WHERE word_id = ?
            """, (word_id,))
            word_dict['synonyms'] = [r['synonym'] for r in cursor.fetchall()]

            # Get antonyms
            cursor.execute("""
                SELECT antonym FROM antonyms WHERE word_id = ?
            """, (word_id,))
            word_dict['antonyms'] = [r['antonym'] for r in cursor.fetchall()]
        else:
            word_dict['synonyms'] = []
            word_dict['antonyms'] = []

        return word_dict

    def search_words_fuzzy(self, pattern: str, limit: int = 10) -> List[str]:
        """
        Search for words matching a pattern.

        Args:
            pattern: Search pattern (supports % and _ wildcards)
            limit: Maximum number of results

        Returns:
            List of matching words
        """
        cursor = self.conn.cursor()
        cursor.execute("""
            SELECT word FROM words
            WHERE word LIKE ? COLLATE NOCASE
            ORDER BY word
            LIMIT ?
        """, (f"{pattern}%", limit))

        results = [r['word'] for r in cursor.fetchall()]

        # Also search custom words
        cursor.execute("""
            SELECT word FROM custom_words
            WHERE word LIKE ? COLLATE NOCASE
            ORDER BY word
            LIMIT ?
        """, (f"{pattern}%", limit - len(results)))

        results.extend([r['word'] for r in cursor.fetchall()])

        return results

    def add_bookmark(self, word: str) -> bool:
        """
        Add a word to bookmarks.

        Args:
            word: Word to bookmark

        Returns:
            True if added successfully, False if already exists
        """
        try:
            cursor = self.conn.cursor()
            cursor.execute("""
                INSERT INTO bookmarks (word) VALUES (?)
            """, (word,))
            self.conn.commit()
            return True
        except sqlite3.IntegrityError:
            return False

    def remove_bookmark(self, word: str) -> bool:
        """
        Remove a word from bookmarks.

        Args:
            word: Word to remove

        Returns:
            True if removed successfully, False if not found
        """
        cursor = self.conn.cursor()
        cursor.execute("""
            DELETE FROM bookmarks WHERE word = ? COLLATE NOCASE
        """, (word,))
        self.conn.commit()
        return cursor.rowcount > 0

    def get_bookmarks(self) -> List[str]:
        """Get all bookmarked words."""
        cursor = self.conn.cursor()
        cursor.execute("""
            SELECT word FROM bookmarks ORDER BY created_at DESC
        """)
        return [r['word'] for r in cursor.fetchall()]

    def is_bookmarked(self, word: str) -> bool:
        """Check if a word is bookmarked."""
        cursor = self.conn.cursor()
        cursor.execute("""
            SELECT 1 FROM bookmarks WHERE word = ? COLLATE NOCASE
        """, (word,))
        return cursor.fetchone() is not None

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
            The ID of the inserted word
        """
        cursor = self.conn.cursor()
        cursor.execute("""
            INSERT INTO custom_words (word, definition, pronunciation, part_of_speech)
            VALUES (?, ?, ?, ?)
        """, (word, definition, pronunciation, part_of_speech))
        self.conn.commit()
        return cursor.lastrowid

    def get_word_of_day(self, date: str = None) -> Optional[str]:
        """
        Get the word of the day for a specific date.

        Args:
            date: Date in YYYY-MM-DD format (defaults to today)

        Returns:
            Word of the day or None
        """
        if date is None:
            date = datetime.now().strftime('%Y-%m-%d')

        cursor = self.conn.cursor()
        cursor.execute("""
            SELECT word FROM word_of_day WHERE date = ?
        """, (date,))

        row = cursor.fetchone()
        return row['word'] if row else None

    def set_word_of_day(self, word: str, date: str = None) -> bool:
        """
        Set the word of the day for a specific date.

        Args:
            word: The word to set
            date: Date in YYYY-MM-DD format (defaults to today)

        Returns:
            True if set successfully, False if already exists
        """
        if date is None:
            date = datetime.now().strftime('%Y-%m-%d')

        try:
            cursor = self.conn.cursor()
            cursor.execute("""
                INSERT INTO word_of_day (word, date) VALUES (?, ?)
            """, (word, date))
            self.conn.commit()
            return True
        except sqlite3.IntegrityError:
            return False

    def get_random_word(self) -> Optional[str]:
        """Get a random word from the dictionary."""
        cursor = self.conn.cursor()
        cursor.execute("""
            SELECT word FROM words ORDER BY RANDOM() LIMIT 1
        """)
        row = cursor.fetchone()
        return row['word'] if row else None

    def get_word_count(self) -> Tuple[int, int]:
        """
        Get count of words in the dictionary.

        Returns:
            Tuple of (main_dictionary_count, custom_words_count)
        """
        cursor = self.conn.cursor()

        cursor.execute("SELECT COUNT(*) as count FROM words")
        main_count = cursor.fetchone()['count']

        cursor.execute("SELECT COUNT(*) as count FROM custom_words")
        custom_count = cursor.fetchone()['count']

        return main_count, custom_count
