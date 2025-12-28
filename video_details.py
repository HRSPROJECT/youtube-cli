"""Video details module for displaying comprehensive video information."""

from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich import box
from datetime import datetime

console = Console()


def format_number(num):
    """Format large numbers with K, M, B suffixes."""
    if num >= 1_000_000_000:
        return f"{num/1_000_000_000:.1f}B"
    elif num >= 1_000_000:
        return f"{num/1_000_000:.1f}M"
    elif num >= 1_000:
        return f"{num/1_000:.1f}K"
    return str(num)


def format_date(date_str):
    """Format ISO date to readable format."""
    try:
        dt = datetime.fromisoformat(date_str.replace('Z', '+00:00'))
        return dt.strftime('%B %d, %Y')
    except:
        return date_str


def get_video_details(youtube, video_id):
    """
    Fetch comprehensive video details.
    
    Args:
        youtube: Authenticated YouTube API service
        video_id (str): YouTube video ID
        
    Returns:
        dict: Video details or None if failed
    """
    try:
        response = youtube.videos().list(
            part='snippet,statistics,contentDetails',
            id=video_id
        ).execute()
        
        if response.get('items'):
            return response['items'][0]
        return None
    except Exception as e:
        console.print(f"[red]Error fetching video details: {e}[/red]")
        return None


def display_video_details(youtube, video_id):
    """
    Display detailed video information.
    
    Args:
        youtube: Authenticated YouTube API service
        video_id (str): YouTube video ID
    """
    video = get_video_details(youtube, video_id)
    
    if not video:
        console.print("[red]Could not fetch video details[/red]")
        return
    
    snippet = video['snippet']
    statistics = video.get('statistics', {})
    
    # Create details panel
    console.print()
    console.print(Panel.fit(
        f"[bold white]{snippet['title']}[/bold white]",
        border_style="cyan",
        title="📹 Video Details"
    ))
    
    # Channel and date info
    console.print(f"\n[cyan]Channel:[/cyan] [white]{snippet['channelTitle']}[/white]")
    console.print(f"[cyan]Published:[/cyan] [white]{format_date(snippet['publishedAt'])}[/white]")
    
    # Statistics
    stats_table = Table(show_header=False, box=None, padding=(0, 2))
    stats_table.add_row(
        "[yellow]👁️  Views:[/yellow]",
        f"[white]{format_number(int(statistics.get('viewCount', 0)))}[/white]"
    )
    stats_table.add_row(
        "[green]👍 Likes:[/green]",
        f"[white]{format_number(int(statistics.get('likeCount', 0)))}[/white]"
    )
    stats_table.add_row(
        "[cyan]💬 Comments:[/cyan]",
        f"[white]{format_number(int(statistics.get('commentCount', 0)))}[/white]"
    )
    
    console.print()
    console.print(stats_table)
    
    # Description
    description = snippet.get('description', 'No description available')
    if len(description) > 300:
        description = description[:300] + "..."
    
    console.print(f"\n[cyan]Description:[/cyan]")
    console.print(Panel(description, border_style="dim", box=box.ROUNDED))
    
    # Tags
    tags = snippet.get('tags', [])
    if tags:
        tag_str = " ".join([f"[dim]#{tag}[/dim]" for tag in tags[:10]])
        console.print(f"\n[cyan]Tags:[/cyan] {tag_str}")
    
    console.print()
