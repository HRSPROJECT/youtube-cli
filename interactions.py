"""Video interaction module for likes, dislikes, and ratings."""

from rich.console import Console
from rich.panel import Panel

console = Console()


def get_video_rating(youtube, video_id):
    """
    Get the authenticated user's rating for a video.
    
    Args:
        youtube: Authenticated YouTube API service
        video_id (str): YouTube video ID
        
    Returns:
        str: 'like', 'dislike', or 'none'
    """
    try:
        response = youtube.videos().getRating(id=video_id).execute()
        if response.get('items'):
            return response['items'][0]['rating']
        return 'none'
    except Exception as e:
        console.print(f"[red]Error getting video rating: {e}[/red]")
        return 'none'


def like_video(youtube, video_id):
    """
    Like a video.
    
    Args:
        youtube: Authenticated YouTube API service
        video_id (str): YouTube video ID
        
    Returns:
        bool: True if successful
    """
    try:
        youtube.videos().rate(id=video_id, rating='like').execute()
        console.print("[green]✓ Video liked![/green]")
        return True
    except Exception as e:
        console.print(f"[red]Error liking video: {e}[/red]")
        return False


def dislike_video(youtube, video_id):
    """
    Dislike a video.
    
    Args:
        youtube: Authenticated YouTube API service
        video_id (str): YouTube video ID
        
    Returns:
        bool: True if successful
    """
    try:
        youtube.videos().rate(id=video_id, rating='dislike').execute()
        console.print("[green]✓ Video disliked[/green]")
        return True
    except Exception as e:
        console.print(f"[red]Error disliking video: {e}[/red]")
        return False


def remove_rating(youtube, video_id):
    """
    Remove like/dislike from a video.
    
    Args:
        youtube: Authenticated YouTube API service
        video_id (str): YouTube video ID
        
    Returns:
        bool: True if successful
    """
    try:
        youtube.videos().rate(id=video_id, rating='none').execute()
        console.print("[green]✓ Rating removed[/green]")
        return True
    except Exception as e:
        console.print(f"[red]Error removing rating: {e}[/red]")
        return False


def show_rating_status(youtube, video_id):
    """
    Display the current rating status for a video.
    
    Args:
        youtube: Authenticated YouTube API service
        video_id (str): YouTube video ID
    """
    rating = get_video_rating(youtube, video_id)
    
    if rating == 'like':
        console.print("[green]👍 You liked this video[/green]")
    elif rating == 'dislike':
        console.print("[red]👎 You disliked this video[/red]")
    else:
        console.print("[dim]No rating[/dim]")
