# Offline Dictionary App

A compact and fast dictionary application that runs entirely offline. Built with Python and SQLite for quick lookups without requiring internet access.

## Features

### Core Features
- **Instant Search**: Fast word lookups from local SQLite database
- **Comprehensive Definitions**: Detailed word definitions with usage examples
- **Synonyms & Antonyms**: Related words for better understanding
- **Bookmarks**: Save frequently referenced terms for quick access
- **100% Offline**: No internet connection required

### Optional Features
- **Word of the Day**: Daily vocabulary enrichment
- **Pronunciation Guides**: Phonetic pronunciations for words
- **Custom Words**: Add your own words and definitions
- **Fast Performance**: Optimized SQLite queries for instant results

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd offline-dictionary-app
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Initialize the database:
```bash
python -m dictionary.cli init
```

## Usage

### Search for a word
```bash
python -m dictionary.cli search <word>
```

### View word details
```bash
python -m dictionary.cli define <word>
```

### Bookmark management
```bash
# Add bookmark
python -m dictionary.cli bookmark add <word>

# List bookmarks
python -m dictionary.cli bookmark list

# Remove bookmark
python -m dictionary.cli bookmark remove <word>
```

### Word of the Day
```bash
python -m dictionary.cli wotd
```

### Add custom word
```bash
python -m dictionary.cli add <word> --definition "Your definition" --pronunciation "pronunciation"
```

### List all commands
```bash
python -m dictionary.cli --help
```

## Project Structure

```
offline-dictionary-app/
├── dictionary/
│   ├── __init__.py
│   ├── cli.py              # Command-line interface
│   ├── database.py         # Database operations
│   ├── dictionary.py       # Core dictionary logic
│   └── data_loader.py      # Sample data loader
├── tests/
│   └── test_dictionary.py
├── .gitignore
├── requirements.txt
└── README.md
```

## Database Schema

The application uses SQLite with the following tables:
- **words**: Main word entries with definitions and pronunciations
- **synonyms**: Word synonyms
- **antonyms**: Word antonyms
- **bookmarks**: User-saved bookmarks
- **custom_words**: User-added custom words
- **word_of_day**: Daily word tracking

## Development

### Run tests
```bash
pytest
```

### Code formatting
```bash
black dictionary/
```

### Linting
```bash
flake8 dictionary/
```

## License

MIT License

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.
