"""Share functionality for YouTube videos."""

import subprocess
from rich.console import Console
from rich.panel import Panel

console = Console()


def copy_to_clipboard(text):
    """
    Copy text to system clipboard.
    
    Args:
        text (str): Text to copy
        
    Returns:
        bool: True if successful
    """
    try:
        # macOS clipboard
        process = subprocess.Popen(
            ['pbcopy'],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE
        )
        process.communicate(text.encode('utf-8'))
        return True
    except Exception as e:
        console.print(f"[red]Error copying to clipboard: {e}[/red]")
        return False


def share_video(video_id, title=""):
    """
    Display share options for a video.
    
    Args:
        video_id (str): YouTube video ID
        title (str): Video title
    """
    video_url = f'https://www.youtube.com/watch?v={video_id}'
    short_url = f'https://youtu.be/{video_id}'
    
    console.print()
    console.print(Panel.fit(
        "[bold cyan]📤 Share Video[/bold cyan]",
        border_style="cyan"
    ))
    console.print()
    
    if title:
        console.print(f"[white]{title}[/white]\n")
    
    console.print(f"[cyan]Full URL:[/cyan]")
    console.print(f"[white]{video_url}[/white]\n")
    
    console.print(f"[cyan]Short URL:[/cyan]")
    console.print(f"[white]{short_url}[/white]\n")
    
    # Copy to clipboard
    if copy_to_clipboard(short_url):
        console.print("[green]✓ Short URL copied to clipboard![/green]\n")
    
    console.print("[dim]You can now paste this link anywhere![/dim]")
    console.print()
