#!/usr/bin/env python3
"""
YouTube CLI - A command-line interface for YouTube
Watch YouTube videos from your terminal!
"""

import sys
import inquirer
from rich.console import Console
from rich.panel import Panel
from rich import box

import config
from auth import get_authenticated_service, check_authentication
from search import search_interface
from history import history_interface
from player import check_mpv_installed

console = Console()


def print_banner():
    """Print application banner."""
    banner = """
[bold red]╔═══════════════════════════════════════╗[/bold red]
[bold red]║                                       ║[/bold red]
[bold red]║[/bold red]  [bold white]🎬  YouTube CLI Tool  🎬[/bold white]          [bold red]║[/bold red]
[bold red]║                                       ║[/bold red]
[bold red]║[/bold red]  [dim]Watch YouTube from your terminal[/dim]  [bold red]║[/bold red]
[bold red]║                                       ║[/bold red]
[bold red]╚═══════════════════════════════════════╝[/bold red]
    """
    console.print(banner)


def check_dependencies():
    """Check if required dependencies are installed."""
    issues = []
    
    # Check mpv
    if not check_mpv_installed():
        issues.append("mpv is not installed. Install with: brew install mpv")
    
    return issues


def main_menu(youtube):
    """
    Display main menu and handle navigation.
    
    Args:
        youtube: Authenticated YouTube API service
    """
    while True:
        console.clear()
        print_banner()
        
        console.print("\n[cyan]What would you like to do?[/cyan]\n")
        
        questions = [
            inquirer.List('action',
                         message="Select an option",
                         choices=[
                             '🔍 Search YouTube',
                             '📜 View History (Liked Videos)',
                             '🚪 Exit'
                         ])
        ]
        
        answers = inquirer.prompt(questions)
        
        if not answers:
            break
        
        action = answers['action']
        
        if '🔍 Search' in action:
            search_interface(youtube)
        elif '📜 View History' in action:
            history_interface(youtube)
        elif '🚪 Exit' in action:
            console.print("\n[cyan]Thanks for using YouTube CLI! Goodbye! 👋[/cyan]\n")
            break


def main():
    """Main entry point."""
    try:
        # Check if first-time setup is needed
        from setup_wizard import check_and_run_setup
        if not check_and_run_setup():
            # User cancelled setup or it failed
            sys.exit(0)
        
        console.clear()
        print_banner()
        
        # Check dependencies
        console.print("\n[cyan]Checking dependencies...[/cyan]")
        issues = check_dependencies()
        
        if issues:
            console.print("\n[yellow]⚠️  Setup required:[/yellow]\n")
            for issue in issues:
                console.print(f"  • {issue}")
            console.print("\n[cyan]Please resolve these issues and try again.[/cyan]\n")
            sys.exit(1)
        
        console.print("[green]✓ All dependencies found![/green]\n")
        
        # Authenticate
        console.print("[cyan]Authenticating with YouTube...[/cyan]")
        youtube = get_authenticated_service()
        
        console.print("[green]✓ Authentication successful![/green]\n")
        
        # Start main menu
        main_menu(youtube)
        
    except KeyboardInterrupt:
        console.print("\n\n[yellow]Interrupted by user. Goodbye! 👋[/yellow]\n")
        sys.exit(0)
    except FileNotFoundError as e:
        console.print(f"\n[red]Error: {e}[/red]\n")
        sys.exit(1)
    except Exception as e:
        console.print(f"\n[red]Unexpected error: {e}[/red]\n")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == '__main__':
    main()
