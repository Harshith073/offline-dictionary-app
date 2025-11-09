"""
Comprehensive tests for the Offline Dictionary Application.
"""

import pytest
import os
import tempfile
from datetime import datetime
from dictionary.database import DatabaseManager
from dictionary.dictionary import OfflineDictionary


class TestDatabaseManager:
    """Test DatabaseManager class."""

    @pytest.fixture
    def temp_db(self):
        """Create a temporary database for testing."""
        fd, path = tempfile.mkstemp(suffix='.db')
        os.close(fd)
        yield path
        if os.path.exists(path):
            os.unlink(path)

    @pytest.fixture
    def db_manager(self, temp_db):
        """Create a DatabaseManager instance with temporary database."""
        manager = DatabaseManager(temp_db)
        with manager:
            manager.initialize_database()
        return manager

    def test_database_initialization(self, temp_db):
        """Test database initialization creates all required tables."""
        manager = DatabaseManager(temp_db)
        with manager:
            manager.initialize_database()

            cursor = manager.conn.cursor()
            cursor.execute("""
                SELECT name FROM sqlite_master
                WHERE type='table'
                ORDER BY name
            """)
            tables = [row[0] for row in cursor.fetchall()]

            assert 'words' in tables
            assert 'synonyms' in tables
            assert 'antonyms' in tables
            assert 'bookmarks' in tables
            assert 'custom_words' in tables
            assert 'word_of_day' in tables

    def test_add_word(self, db_manager):
        """Test adding a word to the database."""
        with db_manager:
            word_id = db_manager.add_word(
                word='test',
                definition='A procedure for evaluation',
                pronunciation='test',
                part_of_speech='noun'
            )
            assert word_id > 0

            result = db_manager.search_word('test')
            assert result is not None
            assert result['word'] == 'test'
            assert result['definition'] == 'A procedure for evaluation'

    def test_add_synonyms_and_antonyms(self, db_manager):
        """Test adding synonyms and antonyms."""
        with db_manager:
            word_id = db_manager.add_word(
                word='happy',
                definition='Feeling pleasure or joy'
            )

            db_manager.add_synonyms(word_id, ['joyful', 'glad', 'cheerful'])
            db_manager.add_antonyms(word_id, ['sad', 'unhappy'])

            result = db_manager.search_word('happy')
            assert len(result['synonyms']) == 3
            assert 'joyful' in result['synonyms']
            assert len(result['antonyms']) == 2
            assert 'sad' in result['antonyms']

    def test_search_word_case_insensitive(self, db_manager):
        """Test that word search is case-insensitive."""
        with db_manager:
            db_manager.add_word('Python', 'A programming language')

            result1 = db_manager.search_word('python')
            result2 = db_manager.search_word('PYTHON')
            result3 = db_manager.search_word('Python')

            assert result1 is not None
            assert result2 is not None
            assert result3 is not None
            assert result1['word'] == result2['word'] == result3['word']

    def test_search_words_fuzzy(self, db_manager):
        """Test fuzzy word search."""
        with db_manager:
            db_manager.add_word('python', 'A programming language')
            db_manager.add_word('pythonic', 'Python-like')
            db_manager.add_word('pyramid', 'A structure')

            results = db_manager.search_words_fuzzy('py')
            assert len(results) >= 2
            assert 'python' in results or 'Python' in results

    def test_bookmarks(self, db_manager):
        """Test bookmark functionality."""
        with db_manager:
            # Add bookmark
            assert db_manager.add_bookmark('test') is True

            # Try adding duplicate
            assert db_manager.add_bookmark('test') is False

            # Check if bookmarked
            assert db_manager.is_bookmarked('test') is True

            # Get all bookmarks
            bookmarks = db_manager.get_bookmarks()
            assert 'test' in bookmarks

            # Remove bookmark
            assert db_manager.remove_bookmark('test') is True
            assert db_manager.is_bookmarked('test') is False

    def test_custom_words(self, db_manager):
        """Test custom word addition."""
        with db_manager:
            word_id = db_manager.add_custom_word(
                word='myword',
                definition='My custom definition',
                pronunciation='my-word'
            )
            assert word_id > 0

            result = db_manager.search_word('myword')
            assert result is not None
            assert result['definition'] == 'My custom definition'
            assert result['source'] == 'custom'

    def test_word_of_day(self, db_manager):
        """Test word of the day functionality."""
        with db_manager:
            today = datetime.now().strftime('%Y-%m-%d')

            # Set word of the day
            assert db_manager.set_word_of_day('test', today) is True

            # Try setting again (should fail)
            assert db_manager.set_word_of_day('another', today) is False

            # Get word of the day
            word = db_manager.get_word_of_day(today)
            assert word == 'test'

    def test_word_count(self, db_manager):
        """Test getting word counts."""
        with db_manager:
            db_manager.add_word('word1', 'Definition 1')
            db_manager.add_word('word2', 'Definition 2')
            db_manager.add_custom_word('custom1', 'Custom definition')

            main_count, custom_count = db_manager.get_word_count()
            assert main_count == 2
            assert custom_count == 1

    def test_random_word(self, db_manager):
        """Test getting a random word."""
        with db_manager:
            db_manager.add_word('word1', 'Definition 1')
            db_manager.add_word('word2', 'Definition 2')

            random_word = db_manager.get_random_word()
            assert random_word in ['word1', 'word2']


class TestOfflineDictionary:
    """Test OfflineDictionary class."""

    @pytest.fixture
    def temp_db(self):
        """Create a temporary database for testing."""
        fd, path = tempfile.mkstemp(suffix='.db')
        os.close(fd)
        yield path
        if os.path.exists(path):
            os.unlink(path)

    @pytest.fixture
    def dictionary(self, temp_db):
        """Create an OfflineDictionary instance."""
        dictionary = OfflineDictionary(temp_db)
        dictionary.initialize()
        return dictionary

    def test_initialization(self, dictionary):
        """Test dictionary initialization."""
        stats = dictionary.get_statistics()
        assert stats['total_words'] == 0
        assert stats['bookmarks'] == 0

    def test_add_and_search_word(self, dictionary):
        """Test adding and searching for a word."""
        dictionary.add_word(
            word='serendipity',
            definition='A fortunate accident',
            pronunciation='ser-uhn-DIP-i-tee',
            synonyms=['luck', 'fortune'],
            antonyms=['misfortune']
        )

        result = dictionary.search('serendipity')
        assert result is not None
        assert result['word'] == 'serendipity'
        assert result['definition'] == 'A fortunate accident'
        assert 'luck' in result['synonyms']
        assert 'misfortune' in result['antonyms']

    def test_find_words(self, dictionary):
        """Test finding words by pattern."""
        dictionary.add_word('apple', 'A fruit')
        dictionary.add_word('application', 'A software program')
        dictionary.add_word('apply', 'To put to use')

        results = dictionary.find_words('app')
        assert len(results) >= 2

    def test_bookmark_operations(self, dictionary):
        """Test bookmark operations."""
        dictionary.add_word('bookmark', 'A saved reference')

        # Add bookmark
        assert dictionary.add_bookmark('bookmark') is True

        # Check if bookmarked
        assert dictionary.is_bookmarked('bookmark') is True

        # Get bookmarks
        bookmarks = dictionary.get_bookmarks()
        assert 'bookmark' in bookmarks

        # Remove bookmark
        assert dictionary.remove_bookmark('bookmark') is True
        assert dictionary.is_bookmarked('bookmark') is False

    def test_custom_word(self, dictionary):
        """Test adding custom words."""
        word_id = dictionary.add_custom_word(
            word='techie',
            definition='A tech-savvy person',
            pronunciation='tek-ee'
        )
        assert word_id > 0

        result = dictionary.search('techie')
        assert result is not None
        assert result['definition'] == 'A tech-savvy person'

    def test_word_of_day(self, dictionary):
        """Test word of the day."""
        dictionary.add_word('daily', 'Occurring every day')

        result = dictionary.get_word_of_day()
        assert result is not None
        assert 'word' in result

    def test_statistics(self, dictionary):
        """Test getting statistics."""
        dictionary.add_word('word1', 'Definition 1')
        dictionary.add_custom_word('custom1', 'Custom definition')
        dictionary.add_bookmark('word1')

        stats = dictionary.get_statistics()
        assert stats['dictionary_words'] == 1
        assert stats['custom_words'] == 1
        assert stats['total_words'] == 2
        assert stats['bookmarks'] == 1

    def test_format_word_info(self, dictionary):
        """Test formatting word information."""
        word_info = {
            'word': 'test',
            'definition': 'A trial',
            'pronunciation': 'test',
            'part_of_speech': 'noun',
            'example': 'This is a test.',
            'etymology': 'From Latin',
            'synonyms': ['trial', 'exam'],
            'antonyms': []
        }

        formatted = dictionary.format_word_info(word_info)
        assert 'TEST' in formatted
        assert 'trial' in formatted.lower()
        assert 'Pronunciation:' in formatted


class TestIntegration:
    """Integration tests for the complete dictionary system."""

    @pytest.fixture
    def temp_db(self):
        """Create a temporary database for testing."""
        fd, path = tempfile.mkstemp(suffix='.db')
        os.close(fd)
        yield path
        if os.path.exists(path):
            os.unlink(path)

    def test_complete_workflow(self, temp_db):
        """Test a complete user workflow."""
        # Initialize dictionary
        dictionary = OfflineDictionary(temp_db)
        dictionary.initialize()

        # Add a word
        dictionary.add_word(
            word='workflow',
            definition='A sequence of tasks',
            pronunciation='WURK-floh',
            part_of_speech='noun',
            synonyms=['process', 'procedure'],
            antonyms=['chaos']
        )

        # Search for the word
        result = dictionary.search('workflow')
        assert result is not None

        # Bookmark it
        assert dictionary.add_bookmark('workflow') is True

        # Verify bookmark
        assert dictionary.is_bookmarked('workflow') is True

        # Add a custom word
        dictionary.add_custom_word('myterm', 'My special term')

        # Check statistics
        stats = dictionary.get_statistics()
        assert stats['dictionary_words'] == 1
        assert stats['custom_words'] == 1
        assert stats['bookmarks'] == 1

        # Search for custom word
        custom_result = dictionary.search('myterm')
        assert custom_result is not None

    def test_multiple_users_scenario(self, temp_db):
        """Test scenario with multiple operations."""
        dictionary = OfflineDictionary(temp_db)
        dictionary.initialize()

        # Add multiple words
        words = ['alpha', 'beta', 'gamma', 'delta']
        for word in words:
            dictionary.add_word(word, f'Definition of {word}')

        # Bookmark some
        dictionary.add_bookmark('alpha')
        dictionary.add_bookmark('gamma')

        # Verify bookmarks
        bookmarks = dictionary.get_bookmarks()
        assert len(bookmarks) == 2

        # Search for words
        for word in words:
            result = dictionary.search(word)
            assert result is not None

        # Get statistics
        stats = dictionary.get_statistics()
        assert stats['total_words'] == 4
        assert stats['bookmarks'] == 2


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
