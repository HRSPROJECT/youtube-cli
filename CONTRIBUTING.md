# Contributing to YouTube CLI

First off, thank you for considering contributing to YouTube CLI! It's people like you that make this tool better for everyone.

## Code of Conduct

This project and everyone participating in it is governed by common sense and respect. Be kind, be professional, and be collaborative.

## How Can I Contribute?

### Reporting Bugs

Before creating bug reports, please check the existing issues to avoid duplicates. When you create a bug report, include as many details as possible:

- **Use a clear and descriptive title**
- **Describe the exact steps to reproduce the problem**
- **Provide specific examples**
- **Describe the behavior you observed and what you expected**
- **Include screenshots if relevant**
- **Include your environment** (OS, Python version, mpv version)

### Suggesting Enhancements

Enhancement suggestions are welcome! Please provide:

- **A clear and descriptive title**
- **A detailed description of the proposed functionality**
- **Examples of how it would be used**
- **Why this enhancement would be useful**

### Pull Requests

1. Fork the repo and create your branch from `main`
2. If you've added code, add tests if applicable
3. Ensure your code follows the existing style
4. Make sure your code lints (run `flake8`)
5. Update the README.md if needed
6. Write a clear commit message

## Development Setup

```bash
# Clone your fork
git clone https://github.com/yourusername/youtube-cli.git
cd youtube-cli

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install in development mode
pip install -e .

# Install development dependencies
pip install -e ".[dev]"
```

## Code Style

- Follow PEP 8 guidelines
- Use meaningful variable names
- Add docstrings to functions and classes
- Keep functions focused and concise
- Add comments for complex logic

## Testing

```bash
# Run tests
pytest

# Format code
black .

# Lint code
flake8 .
```

## Project Structure

```
youtube-cli/
├── yt_cli.py           # Main entry point
├── auth.py             # OAuth2 authentication
├── search.py           # Search functionality
├── history.py          # History viewing
├── player.py           # Video playback
├── interactions.py     # Likes/dislikes
├── video_details.py    # Video information
├── comments.py         # Comment system
├── share.py            # Sharing functionality
├── config.py           # Configuration
└── save_geometry.lua   # MPV window persistence
```

## Commit Message Guidelines

- Use the present tense ("Add feature" not "Added feature")
- Use the imperative mood ("Move cursor to..." not "Moves cursor to...")
- Limit the first line to 72 characters
- Reference issues and pull requests after the first line

## Questions?

Feel free to open an issue with your question. We're here to help!

## License

By contributing, you agree that your contributions will be licensed under the MIT License.
