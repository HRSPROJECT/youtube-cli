"""YouTube search functionality."""

import inquirer
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from isodate import parse_duration

import config
from player import play_video

console = Console()


def format_duration(duration_str):
    """
    Format ISO 8601 duration to readable format.
    
    Args:
        duration_str (str): ISO 8601 duration string
        
    Returns:
        str: Formatted duration (e.g., "5:30")
    """
    try:
        duration = parse_duration(duration_str)
        total_seconds = int(duration.total_seconds())
        
        hours = total_seconds // 3600
        minutes = (total_seconds % 3600) // 60
        seconds = total_seconds % 60
        
        if hours > 0:
            return f"{hours}:{minutes:02d}:{seconds:02d}"
        else:
            return f"{minutes}:{seconds:02d}"
    except:
        return "N/A"


def is_short(duration_str):
    """
    Determine if video is a YouTube Short based on duration.
    
    Args:
        duration_str (str): ISO 8601 duration string
        
    Returns:
        bool: True if video is a Short
    """
    try:
        duration = parse_duration(duration_str)
        return duration.total_seconds() <= config.SHORTS_DURATION_THRESHOLD
    except:
        return False


def search_youtube(youtube, query, max_results=None):
    """
    Search YouTube and return results.
    
    Args:
        youtube: Authenticated YouTube API service
        query (str): Search query
        max_results (int): Maximum number of results
        
    Returns:
        list: List of video data dictionaries
    """
    if max_results is None:
        max_results = config.MAX_SEARCH_RESULTS
    
    try:
        # Search for videos
        search_response = youtube.search().list(
            q=query,
            part='id,snippet',
            maxResults=max_results,
            type='video'
        ).execute()
        
        videos = []
        video_ids = []
        
        for item in search_response.get('items', []):
            if item['id']['kind'] == 'youtube#video':
                video_ids.append(item['id']['videoId'])
        
        # Get video details including duration
        if video_ids:
            videos_response = youtube.videos().list(
                part='contentDetails,statistics',
                id=','.join(video_ids)
            ).execute()
            
            duration_map = {}
            for video in videos_response.get('items', []):
                duration_map[video['id']] = video['contentDetails']['duration']
        
        # Combine search results with duration info
        for item in search_response.get('items', []):
            if item['id']['kind'] == 'youtube#video':
                video_id = item['id']['videoId']
                duration = duration_map.get(video_id, 'PT0S')
                
                videos.append({
                    'id': video_id,
                    'title': item['snippet']['title'],
                    'channel': item['snippet']['channelTitle'],
                    'duration': duration,
                    'is_short': is_short(duration)
                })
        
        return videos
    
    except Exception as e:
        console.print(f"[red]Error searching YouTube: {e}[/red]")
        return []


def display_search_results(videos):
    """
    Display search results in a formatted table.
    
    Args:
        videos (list): List of video data dictionaries
    """
    if not videos:
        console.print("[yellow]No results found.[/yellow]")
        return
    
    table = Table(title="Search Results", show_header=True, header_style="bold cyan")
    table.add_column("#", style="dim", width=4)
    table.add_column("Title", style="white")
    table.add_column("Channel", style="cyan")
    table.add_column("Duration", style="yellow", width=10)
    table.add_column("Type", style="magenta", width=10)
    
    for idx, video in enumerate(videos, 1):
        video_type = "[magenta]Shorts[/magenta]" if video['is_short'] else "[green]Video[/green]"
        duration = format_duration(video['duration'])
        
        table.add_row(
            str(idx),
            video['title'],
            video['channel'],
            duration,
            video_type
        )
    
    console.print(table)


def search_interface(youtube):
    """
    Interactive search interface.
    
    Args:
        youtube: Authenticated YouTube API service
    """
    while True:
        console.print("\n")
        console.print(Panel.fit("🔍 [bold cyan]YouTube Search[/bold cyan]", border_style="cyan"))
        
        # Get search query
        questions = [
            inquirer.Text('query', message="Enter search query (or 'back' to return)")
        ]
        
        answers = inquirer.prompt(questions)
        
        if not answers or answers['query'].lower() in ['back', 'exit', 'quit']:
            break
        
        query = answers['query'].strip()
        if not query:
            continue
        
        console.print(f"\n[cyan]Searching for: {query}...[/cyan]")
        
        videos = search_youtube(youtube, query)
        
        if not videos:
            continue
        
        display_search_results(videos)
        
        # Let user select a video
        video_choices = [
            f"{idx}. {video['title']} {'[Shorts]' if video['is_short'] else '[Video]'}"
            for idx, video in enumerate(videos, 1)
        ]
        video_choices.append("🔙 New search")
        video_choices.append("🚪 Back to main menu")
        
        questions = [
            inquirer.List('selection',
                         message="Select a video to play",
                         choices=video_choices)
        ]
        
        selection = inquirer.prompt(questions)
        
        if not selection:
            break
        
        choice = selection['selection']
        
        if "Back to main menu" in choice:
            break
        elif "New search" in choice:
            continue
        else:
            # Extract index from choice
            try:
                idx = int(choice.split('.')[0]) - 1
                selected_video = videos[idx]
                
                console.print(f"\n[green]Playing: {selected_video['title']}[/green]")
                play_video(youtube, selected_video['id'], selected_video['title'])
                
            except (ValueError, IndexError):
                console.print("[red]Invalid selection[/red]")
