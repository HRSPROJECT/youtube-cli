# YouTube CLI 🎬

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.7+](https://img.shields.io/badge/python-3.7+-blue.svg)](https://www.python.org/downloads/)
[![Code style: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)

A powerful, feature-rich command-line interface for YouTube. Watch videos, read comments, like content, and more - all from your terminal. Designed for productivity and a less distracting YouTube experience.

## Features

### Core Features (Phase 1)
✨ **YouTube Search** - Search for videos and shorts with beautiful CLI formatting  
📜 **Watch History** - View your liked videos (YouTube API limitation)  
🎥 **Video Playback** - Play videos using MPV player  
� **Quality Selection** - Choose from Auto, 4K, 1080p, 720p, 480p, or 360p  
�🔐 **OAuth2 Authentication** - Secure login with your YouTube account  
🎯 **Smart Detection** - Automatically identifies videos vs shorts  

### Interactive Features (Phase 2 - NEW!)
👍 **Like/Dislike Videos** - Rate videos directly from CLI  
💬 **View Comments** - Read all video comments with likes and replies  
✍️ **Post Comments** - Add your own comments to videos  
ℹ️ **Video Details** - See full statistics, description, and metadata  
📤 **Share Videos** - Copy shareable URLs to clipboard  
🎬 **Post-Playback Menu** - Interact with videos after watching  
🔄 **Seamless Navigation** - Flow between all features smoothly  

## Installation

### Via pip (Recommended)

```bash
pip install youtube-cli
```

### From Source

```bash
# Clone the repository
git clone https://github.com/yourusername/youtube-cli.git
cd youtube-cli

# Install
pip install -e .
```

### System Requirements

- **Python 3.7+**
- **mpv media player**: `brew install mpv` (macOS) or your system's package manager

## Prerequisites

Before you begin, ensure you have:

1. **Python 3.7+** installed
2. **mpv** media player installed:
   ```bash
   brew install mpv
   ```

3. **YouTube API Credentials** from Google Cloud Console

## Setup Instructions

### 1. Create Virtual Environment (Recommended)

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Get YouTube API Credentials

**First-time users:** The tool will guide you through this automatically!

When you run `youtube` for the first time, you'll see a setup wizard that:
1. Shows step-by-step instructions for getting credentials
2. Lets you paste the JSON content directly, or
3. Lets you provide the path to your downloaded file

**Manual setup (optional):**
If you prefer to set up manually before running:

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project
3. Enable **YouTube Data API v3**
4. Create **OAuth 2.0 credentials** (Desktop app type)
5. Download the JSON file
6. Save it as `client_secrets.json` in the installation directory

### 4. Run the Application

```bash
# Make sure virtual environment is activated
source venv/bin/activate

# Run the CLI tool
python yt_cli.py
```

On first run, a browser window will open asking you to authorize the application. Grant the necessary permissions to proceed.

## Usage

### Main Menu

When you start the application, you'll see a main menu with options:

- **🔍 Search YouTube** - Search for videos and shorts
- **📜 View History** - Browse your liked videos
- **🚪 Exit** - Close the application

### Searching Videos

1. Select "Search YouTube"
2. Enter your search query
3. Results will show:
   - Video title and channel
   - Duration
   - Type (Video or Shorts)
4. Select a video to play it instantly

### Viewing History

1. Select "View History"
2. Browse your liked videos (YouTube API doesn't provide direct watch history access)
3. Select any video to play

### Playing Videos

**Before playback**, you'll be prompted to select video quality:
- 🚀 Auto (Recommended) - Best quality for your network
- 🎬 4K (2160p) - Ultra HD (if available)
- 📺 1080p - Full HD
- 💻 720p - HD
- 📱 480p - SD
- 📞 360p - Low bandwidth

Videos are then played using MPV with:
- Selected quality streaming
- Full keyboard controls (MPV shortcuts)
- Window title showing video name

## New Interactive Features (Phase 2)

### Post-Playback Menu

After a video finishes playing, you'll see an interactive menu with options:

- **👍 Like this video** - Like the video (saves to your YouTube account)
- **👎 Dislike this video** - Dislike the video
- **🔄 Remove rating** - Remove your like/dislike
- **💬 View Comments** - Browse all video comments
- **✍️ Post a Comment** - Add your own comment
- **ℹ️ Video Details** - See full video information
- **📤 Share Video** - Copy URL to clipboard
- **🔁 Play Again** - Replay the video
- **🔙 Back to Search** - Return to search

### Viewing Comments

Comments display shows:
- Author name
- Comment text
- Like count
- Time posted (relative, e.g., "2 days ago")
- Number of replies

You can:
- Scroll through comments
- Post new comments
- Refresh to see new comments

### Video Details

See comprehensive information:
- Full title and description
- Channel name
- View count, like count, comment count
- Publication date
- Tags

### Share Videos

When you share a video:
- Short URL is automatically copied to clipboard
- Both full and short URLs are displayed
- Easy to paste anywhere

## File Structure

## Contributing

We welcome contributions! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

### Development Setup

```bash
git clone https://github.com/yourusername/youtube-cli.git
cd youtube-cli
python3 -m venv venv
source venv/bin/activate
pip install -e ".[dev]"
```

## Security

See [SECURITY.md](SECURITY.md) for security policies and reporting vulnerabilities.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- Built with [mpv](https://mpv.io/) for video playback
- Uses [yt-dlp](https://github.com/yt-dlp/yt-dlp) for YouTube integration
- Terminal UI powered by [Rich](https://github.com/Textualize/rich) and [Inquirer](https://github.com/magmax/python-inquirer)

## Disclaimer

This project is not affiliated with, endorsed by, or connected to YouTube or Google. Use responsibly and in accordance with YouTube's Terms of Service.

## Support

- 🐛 [Report a bug](https://github.com/yourusername/youtube-cli/issues)
- 💡 [Request a feature](https://github.com/yourusername/youtube-cli/issues)
- 📖 [Read the docs](https://github.com/yourusername/youtube-cli/wiki)

---

Made with ❤️ for terminal enthusiasts who want a focused YouTube experience.
```
yt-cli-2/
├── yt_cli.py           # Main application entry point
├── auth.py             # OAuth2 authentication
├── search.py           # Search functionality
├── history.py          # History viewing
├── player.py           # Video playback
├── config.py           # Configuration settings
├── requirements.txt    # Python dependencies
└── README.md          # This file
```

## Configuration

The application stores credentials in `~/.yt-cli/`:
- `credentials.json` - App configuration (if needed)
- `token.json` - OAuth2 access/refresh tokens

## API Limitations

**Note about Watch History**: Due to YouTube API privacy restrictions, the app shows your "liked videos" instead of full watch history. This is a YouTube API limitation, not an app limitation.

## Troubleshooting

### "client_secrets.json not found"
- Make sure you've downloaded the OAuth credentials from Google Cloud Console
- Save it as `client_secrets.json` in the project directory

### "mpv is not installed"
- Install mpv using: `brew install mpv`

### Authentication Issues
- Delete `~/.yt-cli/token.json` and re-authenticate
- Ensure your OAuth credentials have the correct API scopes enabled

### Videos Won't Play
- Verify mpv is installed: `which mpv`
- Check your internet connection
- Some videos may be region-restricted

## Advanced Configuration

Edit `config.py` to customize:
- `MAX_SEARCH_RESULTS` - Number of search results (default: 20)
- `MAX_HISTORY_RESULTS` - Number of history items (default: 50)
- `SHORTS_DURATION_THRESHOLD` - Duration threshold for shorts detection (default: 60s)

## Privacy & Security

- Your credentials are stored locally in `~/.yt-cli/`
- The app only requests read-only access to YouTube
- No data is sent to third parties
- OAuth tokens are encrypted by Google's libraries

## Contributing

Feel free to submit issues or pull requests!

## License

MIT License - feel free to use and modify as needed.

## Enjoy! 🎉

Happy YouTube watching from your terminal! If you encounter any issues, please check the troubleshooting section or create an issue.
