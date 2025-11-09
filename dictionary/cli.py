"""
Command-line interface for the Offline Dictionary Application.
"""

import click
import os
from tabulate import tabulate
from colorama import init, Fore, Style
from .dictionary import OfflineDictionary
from .data_loader import load_sample_data

# Initialize colorama for cross-platform colored output
init(autoreset=True)

# Default database path
DB_PATH = os.path.join(os.getcwd(), 'dictionary.db')


def print_success(message):
    """Print success message in green."""
    click.echo(f"{Fore.GREEN}{message}{Style.RESET_ALL}")


def print_error(message):
    """Print error message in red."""
    click.echo(f"{Fore.RED}{message}{Style.RESET_ALL}")


def print_info(message):
    """Print info message in blue."""
    click.echo(f"{Fore.BLUE}{message}{Style.RESET_ALL}")


def print_warning(message):
    """Print warning message in yellow."""
    click.echo(f"{Fore.YELLOW}{message}{Style.RESET_ALL}")


@click.group()
@click.version_option(version='1.0.0')
def cli():
    """
    Offline Dictionary - A fast, compact dictionary that works entirely offline.

    Search words, view definitions, manage bookmarks, and more!
    """
    pass


@cli.command()
@click.option('--sample-data', is_flag=True, help='Load sample dictionary data')
def init(sample_data):
    """Initialize the dictionary database."""
    if os.path.exists(DB_PATH):
        click.confirm(
            f'Database already exists at {DB_PATH}. Reinitialize?',
            abort=True
        )

    dictionary = OfflineDictionary(DB_PATH)
    dictionary.initialize()
    print_success(f"Dictionary database initialized at: {DB_PATH}")

    if sample_data:
        click.echo("\nLoading sample dictionary data...")
        count = load_sample_data(dictionary)
        print_success(f"\nLoaded {count} sample words successfully!")


@cli.command()
@click.argument('word')
@click.option('--bookmark', is_flag=True, help='Bookmark this word after viewing')
def search(word, bookmark):
    """Search for a word in the dictionary."""
    dictionary = OfflineDictionary(DB_PATH)
    result = dictionary.search(word)

    if result:
        formatted = dictionary.format_word_info(result)
        click.echo(formatted)

        if dictionary.is_bookmarked(word):
            print_info("This word is bookmarked.")

        if bookmark:
            if dictionary.add_bookmark(word):
                print_success(f"Added '{word}' to bookmarks!")
            else:
                print_warning(f"'{word}' is already bookmarked.")
    else:
        print_error(f"Word '{word}' not found in dictionary.")

        # Suggest similar words
        suggestions = dictionary.find_words(word, limit=5)
        if suggestions:
            print_info("\nDid you mean one of these?")
            for suggestion in suggestions:
                click.echo(f"  - {suggestion}")


@cli.command()
@click.argument('word')
def define(word):
    """Show detailed definition for a word (alias for search)."""
    dictionary = OfflineDictionary(DB_PATH)
    result = dictionary.search(word)

    if result:
        formatted = dictionary.format_word_info(result)
        click.echo(formatted)
    else:
        print_error(f"Word '{word}' not found in dictionary.")


@cli.command()
@click.argument('pattern')
@click.option('--limit', default=10, help='Maximum number of results')
def find(pattern, limit):
    """Find words matching a pattern."""
    dictionary = OfflineDictionary(DB_PATH)
    results = dictionary.find_words(pattern, limit)

    if results:
        print_success(f"Found {len(results)} word(s) matching '{pattern}':\n")
        for i, word in enumerate(results, 1):
            click.echo(f"{i}. {word}")
    else:
        print_error(f"No words found matching '{pattern}'.")


@cli.group()
def bookmark():
    """Manage bookmarked words."""
    pass


@bookmark.command('add')
@click.argument('word')
def bookmark_add(word):
    """Add a word to bookmarks."""
    dictionary = OfflineDictionary(DB_PATH)

    # Check if word exists
    if not dictionary.search(word):
        print_error(f"Word '{word}' not found in dictionary. Cannot bookmark.")
        return

    if dictionary.add_bookmark(word):
        print_success(f"Added '{word}' to bookmarks!")
    else:
        print_warning(f"'{word}' is already bookmarked.")


@bookmark.command('remove')
@click.argument('word')
def bookmark_remove(word):
    """Remove a word from bookmarks."""
    dictionary = OfflineDictionary(DB_PATH)

    if dictionary.remove_bookmark(word):
        print_success(f"Removed '{word}' from bookmarks.")
    else:
        print_error(f"'{word}' is not in bookmarks.")


@bookmark.command('list')
def bookmark_list():
    """List all bookmarked words."""
    dictionary = OfflineDictionary(DB_PATH)
    bookmarks = dictionary.get_bookmarks()

    if bookmarks:
        print_success(f"You have {len(bookmarks)} bookmarked word(s):\n")
        for i, word in enumerate(bookmarks, 1):
            click.echo(f"{i}. {word}")
    else:
        print_info("No bookmarks yet. Add some with 'bookmark add <word>'")


@bookmark.command('view')
@click.argument('word')
def bookmark_view(word):
    """View a bookmarked word's definition."""
    dictionary = OfflineDictionary(DB_PATH)

    if not dictionary.is_bookmarked(word):
        print_error(f"'{word}' is not bookmarked.")
        return

    result = dictionary.search(word)
    if result:
        formatted = dictionary.format_word_info(result)
        click.echo(formatted)


@cli.command()
@click.option('--date', help='Date in YYYY-MM-DD format (defaults to today)')
def wotd(date):
    """Display the word of the day."""
    dictionary = OfflineDictionary(DB_PATH)
    result = dictionary.get_word_of_day(date)

    if result:
        click.echo(f"\n{Fore.CYAN}{'='*60}{Style.RESET_ALL}")
        click.echo(f"{Fore.CYAN}  WORD OF THE DAY{Style.RESET_ALL}")
        click.echo(f"{Fore.CYAN}{'='*60}{Style.RESET_ALL}")
        formatted = dictionary.format_word_info(result)
        click.echo(formatted)
    else:
        print_error("No word of the day available. Initialize the dictionary first.")


@cli.command()
@click.argument('word')
@click.option('--definition', '-d', required=True, help='Word definition')
@click.option('--pronunciation', '-p', help='Phonetic pronunciation')
@click.option('--pos', help='Part of speech (noun, verb, adjective, etc.)')
def add(word, definition, pronunciation, pos):
    """Add a custom word to the dictionary."""
    dictionary = OfflineDictionary(DB_PATH)

    # Check if word already exists
    if dictionary.search(word):
        print_error(f"Word '{word}' already exists in the dictionary.")
        return

    try:
        dictionary.add_custom_word(word, definition, pronunciation, pos)
        print_success(f"Successfully added custom word: '{word}'")
    except Exception as e:
        print_error(f"Error adding word: {e}")


@cli.command()
def stats():
    """Show dictionary statistics."""
    dictionary = OfflineDictionary(DB_PATH)
    stats = dictionary.get_statistics()

    click.echo(f"\n{Fore.CYAN}{'='*60}{Style.RESET_ALL}")
    click.echo(f"{Fore.CYAN}  DICTIONARY STATISTICS{Style.RESET_ALL}")
    click.echo(f"{Fore.CYAN}{'='*60}{Style.RESET_ALL}\n")

    table_data = [
        ['Total Words', stats['total_words']],
        ['Dictionary Words', stats['dictionary_words']],
        ['Custom Words', stats['custom_words']],
        ['Bookmarks', stats['bookmarks']]
    ]

    click.echo(tabulate(table_data, headers=['Metric', 'Count'], tablefmt='grid'))
    click.echo()


@cli.command()
@click.option('--limit', default=20, help='Number of words to display')
def list_all(limit):
    """List all words in the dictionary."""
    dictionary = OfflineDictionary(DB_PATH)
    words = dictionary.find_words('', limit=limit)

    if words:
        print_success(f"Showing {len(words)} words from the dictionary:\n")
        for i, word in enumerate(words, 1):
            click.echo(f"{i}. {word}")

        if len(words) == limit:
            print_info(f"\nShowing first {limit} words. Use --limit to see more.")
    else:
        print_error("Dictionary is empty. Initialize with sample data first.")


@cli.command()
def interactive():
    """Start interactive mode for continuous word lookups."""
    dictionary = OfflineDictionary(DB_PATH)

    print_info("\n=== Interactive Dictionary Mode ===")
    print_info("Type a word to search, or 'quit' to exit.\n")

    while True:
        try:
            word = click.prompt('Search', type=str).strip()

            if word.lower() in ['quit', 'exit', 'q']:
                print_success("Goodbye!")
                break

            if not word:
                continue

            result = dictionary.search(word)
            if result:
                formatted = dictionary.format_word_info(result)
                click.echo(formatted)
            else:
                print_error(f"Word '{word}' not found.")

                # Suggest similar words
                suggestions = dictionary.find_words(word, limit=5)
                if suggestions:
                    print_info("Did you mean one of these?")
                    for suggestion in suggestions:
                        click.echo(f"  - {suggestion}")

        except (KeyboardInterrupt, EOFError):
            print_success("\nGoodbye!")
            break


def main():
    """Main entry point for the CLI."""
    cli()


if __name__ == '__main__':
    main()
