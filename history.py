"""YouTube watch history functionality."""

import inquirer
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from datetime import datetime

import config
from player import play_video

console = Console()


def get_watch_history(youtube, max_results=None):
    """
    Fetch user's YouTube watch history.
    
    Args:
        youtube: Authenticated YouTube API service
        max_results (int): Maximum number of results
        
    Returns:
        list: List of video data dictionaries
    """
    if max_results is None:
        max_results = config.MAX_HISTORY_RESULTS
    
    try:
        # Get the user's watch history playlist
        # Note: This requires appropriate API permissions
        channels_response = youtube.channels().list(
            part='contentDetails',
            mine=True
        ).execute()
        
        if not channels_response.get('items'):
            console.print("[yellow]Could not access your channel information.[/yellow]")
            return []
        
        # Get the "likes" playlist as a proxy for history
        # Note: YouTube API doesn't directly expose watch history for privacy reasons
        # We'll use the liked videos instead
        playlist_id = channels_response['items'][0]['contentDetails']['relatedPlaylists'].get('likes')
        
        if not playlist_id:
            console.print("[yellow]No history data available.[/yellow]")
            return []
        
        videos = []
        
        # Get playlist items
        playlist_response = youtube.playlistItems().list(
            part='snippet,contentDetails',
            playlistId=playlist_id,
            maxResults=max_results
        ).execute()
        
        for item in playlist_response.get('items', []):
            video_id = item['contentDetails']['videoId']
            snippet = item['snippet']
            
            videos.append({
                'id': video_id,
                'title': snippet['title'],
                'channel': snippet['channelTitle'],
                'added_date': snippet.get('publishedAt', ''),
            })
        
        return videos
    
    except Exception as e:
        console.print(f"[red]Error fetching history: {e}[/red]")
        console.print("[yellow]Note: YouTube API has limited access to watch history for privacy.[/yellow]")
        console.print("[yellow]Showing your liked videos instead.[/yellow]")
        return []


def format_date(date_str):
    """
    Format ISO date string to readable format.
    
    Args:
        date_str (str): ISO 8601 date string
        
    Returns:
        str: Formatted date
    """
    try:
        dt = datetime.fromisoformat(date_str.replace('Z', '+00:00'))
        return dt.strftime('%Y-%m-%d %H:%M')
    except:
        return "N/A"


def display_history(videos):
    """
    Display watch history in a formatted table.
    
    Args:
        videos (list): List of video data dictionaries
    """
    if not videos:
        console.print("[yellow]No history found.[/yellow]")
        return
    
    table = Table(title="Your Liked Videos (Watch History)", show_header=True, header_style="bold cyan")
    table.add_column("#", style="dim", width=4)
    table.add_column("Title", style="white")
    table.add_column("Channel", style="cyan")
    table.add_column("Added", style="yellow", width=17)
    
    for idx, video in enumerate(videos, 1):
        table.add_row(
            str(idx),
            video['title'],
            video['channel'],
            format_date(video['added_date'])
        )
    
    console.print(table)


def history_interface(youtube):
    """
    Interactive history viewing interface.
    
    Args:
        youtube: Authenticated YouTube API service
    """
    console.print("\n")
    console.print(Panel.fit("📜 [bold cyan]YouTube History[/bold cyan]", border_style="cyan"))
    console.print("[cyan]Loading your history...[/cyan]")
    
    videos = get_watch_history(youtube)
    
    if not videos:
        console.print("[yellow]No history to display.[/yellow]")
        input("\nPress Enter to continue...")
        return
    
    display_history(videos)
    
    # Let user select a video
    video_choices = [
        f"{idx}. {video['title']}"
        for idx, video in enumerate(videos, 1)
    ]
    video_choices.append("🚪 Back to main menu")
    
    questions = [
        inquirer.List('selection',
                     message="Select a video to play",
                     choices=video_choices)
    ]
    
    selection = inquirer.prompt(questions)
    
    if not selection:
        return
    
    choice = selection['selection']
    
    if "Back to main menu" in choice:
        return
    else:
        # Extract index from choice
        try:
            idx = int(choice.split('.')[0]) - 1
            selected_video = videos[idx]
            
            console.print(f"\n[green]Playing: {selected_video['title']}[/green]")
            play_video(youtube, selected_video['id'], selected_video['title'])
            
        except (ValueError, IndexError):
            console.print("[red]Invalid selection[/red]")
