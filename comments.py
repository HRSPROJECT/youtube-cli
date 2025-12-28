"""Comments module for viewing and posting YouTube comments."""

from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich import box
import inquirer
from datetime import datetime

console = Console()


def format_comment_date(date_str):
    """Format comment date to relative time."""
    try:
        dt = datetime.fromisoformat(date_str.replace('Z', '+00:00'))
        now = datetime.now(dt.tzinfo)
        diff = now - dt
        
        if diff.days > 365:
            years = diff.days // 365
            return f"{years} year{'s' if years > 1 else ''} ago"
        elif diff.days > 30:
            months = diff.days // 30
            return f"{months} month{'s' if months > 1 else ''} ago"
        elif diff.days > 0:
            return f"{diff.days} day{'s' if diff.days > 1 else ''} ago"
        elif diff.seconds > 3600:
            hours = diff.seconds // 3600
            return f"{hours} hour{'s' if hours > 1 else ''} ago"
        elif diff.seconds > 60:
            minutes = diff.seconds // 60
            return f"{minutes} minute{'s' if minutes > 1 else ''} ago"
        else:
            return "just now"
    except:
        return date_str


def get_video_comments(youtube, video_id, max_results=20):
    """
    Fetch top-level comments for a video.
    
    Args:
        youtube: Authenticated YouTube API service
        video_id (str): YouTube video ID
        max_results (int): Maximum number of comments to fetch
        
    Returns:
        list: List of comment data dictionaries
    """
    try:
        response = youtube.commentThreads().list(
            part='snippet',
            videoId=video_id,
            maxResults=max_results,
            order='relevance',
            textFormat='plainText'
        ).execute()
        
        comments = []
        for item in response.get('items', []):
            top_comment = item['snippet']['topLevelComment']['snippet']
            comments.append({
                'id': item['id'],
                'author': top_comment['authorDisplayName'],
                'text': top_comment['textDisplay'],
                'likes': top_comment.get('likeCount', 0),
                'published': top_comment['publishedAt'],
                'reply_count': item['snippet']['totalReplyCount']
            })
        
        return comments
    except Exception as e:
        console.print(f"[red]Error fetching comments: {e}[/red]")
        return []


def display_comments(comments):
    """
    Display comments in a formatted view.
    
    Args:
        comments (list): List of comment data dictionaries
    """
    if not comments:
        console.print("[yellow]No comments found[/yellow]")
        return
    
    console.print()
    console.print(Panel.fit(
        f"[bold cyan]💬 Comments ({len(comments)})[/bold cyan]",
        border_style="cyan"
    ))
    console.print()
    
    for i, comment in enumerate(comments, 1):
        # Comment header
        header = f"[cyan]@{comment['author']}[/cyan] · [dim]{format_comment_date(comment['published'])}[/dim]"
        if comment['likes'] > 0:
            header += f" · [yellow]👍 {comment['likes']}[/yellow]"
        
        console.print(header)
        
        # Comment text
        console.print(f"[white]{comment['text']}[/white]")
        
        # Reply count
        if comment['reply_count'] > 0:
            console.print(f"[dim]  ↳ {comment['reply_count']} repl{'ies' if comment['reply_count'] > 1 else 'y'}[/dim]")
        
        console.print()


def post_comment(youtube, video_id, text):
    """
    Post a new comment on a video.
    
    Args:
        youtube: Authenticated YouTube API service
        video_id (str): YouTube video ID
        text (str): Comment text
        
    Returns:
        bool: True if successful
    """
    try:
        youtube.commentThreads().insert(
            part='snippet',
            body={
                'snippet': {
                    'videoId': video_id,
                    'topLevelComment': {
                        'snippet': {
                            'textOriginal': text
                        }
                    }
                }
            }
        ).execute()
        
        console.print("[green]✓ Comment posted successfully![/green]")
        return True
    except Exception as e:
        console.print(f"[red]Error posting comment: {e}[/red]")
        return False


def comments_interface(youtube, video_id):
    """
    Interactive comments viewing and posting interface.
    
    Args:
        youtube: Authenticated YouTube API service
        video_id (str): YouTube video ID
    """
    while True:
        console.print("\n[cyan]Loading comments...[/cyan]")
        comments = get_video_comments(youtube, video_id)
        
        display_comments(comments)
        
        # Menu options
        choices = [
            '✍️  Post a Comment',
            '🔄 Refresh Comments',
            '🔙 Back'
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
        
        if 'Post a Comment' in action:
            # Get comment text
            comment_q = [
                inquirer.Text('comment', message="Enter your comment (or 'cancel' to abort)")
            ]
            comment_answer = inquirer.prompt(comment_q)
            
            if comment_answer and comment_answer['comment'].lower() != 'cancel':
                post_comment(youtube, video_id, comment_answer['comment'])
        elif 'Back' in action:
            break
