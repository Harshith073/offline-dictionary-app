# Quick Start Guide

Get started with Offline Dictionary in 5 minutes!

## Installation

1. **Install dependencies:**
```bash
pip install -r requirements.txt
```

2. **Initialize the dictionary with sample data:**
```bash
python -m dictionary.cli init --sample-data
```

This creates a `dictionary.db` file with 20 sample words.

## Basic Usage

### Search for a word
```bash
python -m dictionary.cli search serendipity
```

### Find words by pattern
```bash
python -m dictionary.cli find ser
```

### View word of the day
```bash
python -m dictionary.cli wotd
```

### Add a bookmark
```bash
python -m dictionary.cli bookmark add serendipity
```

### List all bookmarks
```bash
python -m dictionary.cli bookmark list
```

### Add your own custom word
```bash
python -m dictionary.cli add myword -d "My custom definition" -p "my-word"
```

### View statistics
```bash
python -m dictionary.cli stats
```

### Interactive mode
```bash
python -m dictionary.cli interactive
```

## Common Commands

| Command | Description |
|---------|-------------|
| `init` | Initialize database |
| `search <word>` | Search for a word |
| `find <pattern>` | Find words matching pattern |
| `define <word>` | Show detailed definition |
| `wotd` | Word of the day |
| `bookmark add <word>` | Add bookmark |
| `bookmark list` | List bookmarks |
| `bookmark remove <word>` | Remove bookmark |
| `add <word> -d <def>` | Add custom word |
| `stats` | Show statistics |
| `interactive` | Interactive mode |
| `--help` | Show help |

## Examples

### Example 1: Learning new words
```bash
# Get word of the day
python -m dictionary.cli wotd

# Bookmark it for later
python -m dictionary.cli bookmark add <word>
```

### Example 2: Building your vocabulary
```bash
# Search for a word
python -m dictionary.cli search eloquent

# Find related words
python -m dictionary.cli find elo
```

### Example 3: Adding custom terminology
```bash
# Add a technical term
python -m dictionary.cli add API \
  -d "Application Programming Interface" \
  -p "A-P-I" \
  --pos "noun"
```

## Tips

- Use `--help` with any command to see available options
- The dictionary is fully offline - no internet required
- Database is stored as `dictionary.db` in your current directory
- Bookmark words you want to review later
- Use interactive mode for continuous lookups

## Running Tests

```bash
pytest
```

## Next Steps

- Check out the full [README.md](README.md) for detailed documentation
- Explore all commands with `python -m dictionary.cli --help`
- Add more words to build your personal dictionary
- Share your custom word collections!

Happy learning!
