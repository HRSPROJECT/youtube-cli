"""Video playback module."""

import subprocess
import shutil
from pathlib import Path
from rich.console import Console
import yt_dlp

import config

console = Console()


def check_mpv_installed():
    """
    Check if mpv is installed on the system.
    
    Returns:
        bool: True if mpv is installed, False otherwise
    """
    return shutil.which(config.PLAYER_COMMAND) is not None


def get_video_url(video_id):
    """
    Get the direct video URL using yt-dlp.
    
    Args:
        video_id (str): YouTube video ID
        
    Returns:
        str: Direct video URL or None if failed
    """
    try:
        ydl_opts = {
            'format': 'best',
            'quiet': True,
            'no_warnings': True,
        }
        
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(f'https://www.youtube.com/watch?v={video_id}', download=False)
            return info.get('url')
    except Exception as e:
        console.print(f"[red]Error getting video URL: {e}[/red]")
        return None


def export_cookies_from_browser():
    """
    Export cookies from browser to a file for yt-dlp.
    
    Returns:
        str: Path to cookies file or None if failed
    """
    import os
    from pathlib import Path
    
    cookies_file = Path.home() / '.yt-cli' / 'cookies.txt'
    
    # Try to extract cookies using yt-dlp
    browsers = ['chrome', 'firefox', 'safari', 'brave', 'edge']
    
    for browser in browsers:
        try:
            console.print(f"[dim]Trying to extract cookies from {browser}...[/dim]")
            # Use yt-dlp to extract cookies
            result = subprocess.run([
                'yt-dlp',
                '--cookies-from-browser', browser,
                '--cookies', str(cookies_file),
                '--skip-download',
                'https://www.youtube.com/watch?v=dQw4w9WgXcQ'  # dummy video
            ], capture_output=True, text=True, timeout=10)
            
            if cookies_file.exists() and cookies_file.stat().st_size > 0:
                console.print(f"[green]✓ Successfully extracted cookies from {browser}[/green]")
                return str(cookies_file)
        except Exception as e:
            continue
    
    return None


def get_default_geometry(quality_format):
    """
    Get default window size based on quality selection.
    
    Args:
        quality_format (str): Selected quality format string
        
    Returns:
        str: Geometry string for mpv
    """
    # Map quality to reasonable window sizes
    if '2160' in quality_format:  # 4K
        return '1920x1080+100+100'  # Start with 1080p size for 4K
    elif '1080' in quality_format:
        return '1920x1080+100+100'
    elif '720' in quality_format:
        return '1280x720+100+100'
    elif '480' in quality_format:
        return '854x480+100+100'
    elif '360' in quality_format:
        return '640x360+100+100'
    else:  # Auto
        return '1280x720+100+100'  # Default to 720p size


def save_geometry(geometry_string):
    """
    Save mpv window geometry to file.
    
    Args:
        geometry_string (str): Geometry string from mpv
    """
    try:
        config.ensure_app_dir()
        with open(config.GEOMETRY_FILE, 'w') as f:
            f.write(geometry_string)
    except Exception as e:
        # Silent fail - not critical
        pass


def load_geometry():
    """
    Load saved mpv window geometry.
    
    Returns:
        str: Saved geometry string or None
    """
    try:
        if config.GEOMETRY_FILE.exists():
            with open(config.GEOMETRY_FILE, 'r') as f:
                return f.read().strip()
    except Exception as e:
        pass
    return None


def select_quality():

    """
    Let user select video quality before playback.
    
    Returns:
        str: ytdl-format string for selected quality
    """
    import inquirer
    
    console.print("\n")
    
    quality_options = [
        '🚀 Auto (Recommended) - Best for your network',
        '🎬 4K (2160p) - Ultra HD',
        '📺 1080p - Full HD',
        '💻 720p - HD',
        '📱 480p - SD',
        '📞 360p - Low'
    ]
    
    questions = [
        inquirer.List('quality',
                     message="Select video quality",
                     choices=quality_options)
    ]
    
    answer = inquirer.prompt(questions)
    
    if not answer:
        return 'bestvideo+bestaudio/best'  # Default to auto
    
    selected = answer['quality']
    
    # Map selection to ytdl format strings
    quality_map = {
        'Auto': 'bestvideo+bestaudio/best',
        '4K': 'bestvideo[height<=2160]+bestaudio/best[height<=2160]',
        '1080p': 'bestvideo[height<=1080]+bestaudio/best[height<=1080]',
        '720p': 'bestvideo[height<=720]+bestaudio/best[height<=720]',
        '480p': 'bestvideo[height<=480]+bestaudio/best[height<=480]',
        '360p': 'bestvideo[height<=360]+bestaudio/best[height<=360]'
    }
    
    # Extract quality key from selection
    for key in quality_map:
        if key in selected:
            return quality_map[key]
    
    return 'bestvideo+bestaudio/best'  # Fallback


def post_playback_menu(youtube, video_id, title=""):

    """
    Show interaction menu after video playback.
    
    Args:
        youtube: Authenticated YouTube API service
        video_id (str): YouTube video ID
        title (str): Video title
    """
    import inquirer
    from interactions import like_video, dislike_video, remove_rating, show_rating_status
    from comments import comments_interface
    from video_details import display_video_details
    from share import share_video
    
    while True:
        console.print("\n")
        
        # Show current rating status
        show_rating_status(youtube, video_id)
        
        # Menu options
        choices = [
            '👍 Like this video',
            '👎 Dislike this video',
            '🔄 Remove rating',
            '💬 View Comments',
            '✍️  Post a Comment',
            'ℹ️  Video Details',
            '📤 Share Video',
            '🔁 Play Again',
            '🔙 Back to Search'
        ]
        
        questions = [
            inquirer.List('action',
                         message="What would you like to do?",
                         choices=choices)
        ]
        
        answer = inquirer.prompt(questions)
        
        if not answer:
            break
        
        action = answer['action']
        
        if '👍 Like' in action:
            like_video(youtube, video_id)
        elif '👎 Dislike' in action:
            dislike_video(youtube, video_id)
        elif 'Remove rating' in action:
            remove_rating(youtube, video_id)
        elif 'View Comments' in action:
            comments_interface(youtube, video_id)
        elif 'Post a Comment' in action:
            from comments import post_comment
            comment_q = [
                inquirer.Text('comment', message="Enter your comment (or 'cancel' to abort)")
            ]
            comment_answer = inquirer.prompt(comment_q)
            if comment_answer and comment_answer['comment'].lower() != 'cancel':
                post_comment(youtube, video_id, comment_answer['comment'])
        elif 'Video Details' in action:
            display_video_details(youtube, video_id)
        elif 'Share Video' in action:
            share_video(video_id, title)
        elif 'Play Again' in action:
            play_video(youtube, video_id, title)
            break
        elif 'Back' in action:
            break


def play_video(youtube, video_id, title=""):
    """
    Play a YouTube video using mpv.
    
    Args:
        youtube: Authenticated YouTube API service
        video_id (str): YouTube video ID
        title (str): Video title for display
    """
    # Check if mpv is installed
    if not check_mpv_installed():
        console.print(f"[red]Error: {config.PLAYER_COMMAND} is not installed![/red]")
        console.print("[yellow]Install mpv using: brew install mpv[/yellow]")
        return
    
    youtube_url = f'https://www.youtube.com/watch?v={video_id}'
    
    console.print(f"\n[cyan]▶ Preparing to play:[/cyan] [white]{title}[/white]")
    console.print(f"[dim]Video ID: {video_id}[/dim]")
    
    # Let user select quality
    quality_format = select_quality()
    
    # Get window geometry (saved or default based on quality)
    saved_geometry = load_geometry()
    if saved_geometry:
        geometry = saved_geometry
        console.print(f"[dim]Using saved window position and size[/dim]")
    else:
        geometry = get_default_geometry(quality_format)
        console.print(f"[dim]Using default window size for selected quality[/dim]")
    
    console.print(f"\n[cyan]Loading video...[/cyan]")
    
    # Try browsers in order of preference
    browsers = ['safari', 'chrome', 'firefox', 'brave']
    
    for browser in browsers:
        try:
            console.print(f"[dim]Attempting playback using {browser} cookies...[/dim]")
            
            # Use mpv with browser cookies directly (no file export)
            # Don't capture output so mpv window can open
            script_path = Path(__file__).parent / 'save_geometry.lua'
            
            mpv_command = [
                config.PLAYER_COMMAND,
                youtube_url,
                '--title=' + (title or 'YouTube Video'),
                f'--ytdl-format={quality_format}',
                f'--ytdl-raw-options=cookies-from-browser={browser}',
                '--ontop',  # Always on top
                f'--geometry={geometry}',  # Window position and size
                f'--script={script_path}',  # Load geometry-saving script
            ]
            
            # Run without capturing output so mpv window opens
            result = subprocess.run(mpv_command)
            
            # If no exception was raised, it worked
            if result.returncode == 0:
                console.print("[green]✓ Playback finished[/green]")
                
                # Show post-playback menu
                post_playback_menu(youtube, video_id, title)
                return
            
        except KeyboardInterrupt:
            console.print("\n[yellow]Playback interrupted by user[/yellow]")
            # Still show menu even if interrupted
            post_playback_menu(youtube, video_id, title)
            return
        except Exception as e:
            # Try next browser
            continue
    
    # If all browsers failed, show instructions
    console.print("\n[red]❌ Could not play video - YouTube bot detection active[/red]\n")
    console.print("[yellow]This is a known YouTube issue. To fix it:[/yellow]\n")
    console.print("1. Open https://www.youtube.com in Chrome")
    console.print("2. Watch any video for a few seconds")
    console.print(f"3. Then try playing this video again: {title}\n")
    console.print("[dim]YouTube rotates cookies frequently to prevent bots.[/dim]")
    console.print("[dim]Opening a video in your browser first refreshes the cookies.[/dim]\n")



