# YouTube CLI - Known Issues & Workarounds

## YouTube Bot Detection Issue

**Problem:** YouTube has aggressive bot detection that prevents automated playback through mpv/yt-dlp, even with valid cookies.

### Why This Happens

YouTube rotates and invalidates cookies frequently to prevent automated access. This is a security measure they've implemented, and it affects all third-party YouTube players.

### Current Status

The error you're seeing:
```
ERROR: [youtube] Sign in to confirm you're not a bot
```

This happens because:
1. YouTube detects that the request is coming from yt-dlp (not a browser)
2. They invalidate/rotate cookies as a security measure
3. Even fresh cookies from Chrome get flagged

### Workarounds

#### Option 1: Use YouTube in Browser (Recommended)
1. Search for videos in the CLI
2. Copy the video title
3. Open YouTube in your browser and search for it there
4. **The CLI is great for discovery, use browser for playback**

#### Option 2: Try Invidious/Piped (Alternative Frontends)
These are privacy-friendly YouTube frontends that might work better:
- https://invidious.io
- https://piped.video

We could modify the CLI to use these APIs instead of official YouTube.

#### Option 3: Wait for YouTube Algorithm Changes
Sometimes YouTube's bot detection relaxes. Try again in a few days/weeks.

### Technical Details

What we've tried:
- ✅ Extracting cookies from Chrome/Firefox/Safari
- ✅ Using `--cookies-from-browser` option
- ✅ Exporting cookies to file
- ✅ Passing cookies via ytdl-raw-options
- ❌ All methods get blocked by YouTube's bot detection

The issue is not with the implementation - it's YouTube actively preventing this use case.

### Recommended Next Steps

1. **Keep using the CLI for search and discovery** - it works great!
2. **Open videos in browser for playback** - most reliable
3. **Consider switching to Invidious/Piped API** - would avoid this issue entirely

Would you like me to:
- Modify the app to use Invidious/Piped instead?
- Add a "Open in Browser" option that opens the video URL?
- Keep the current implementation (search works, playback has limitations)?
