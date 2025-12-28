"""First-run setup wizard for YouTube CLI."""

import os
import json
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt, Confirm
from rich import box
import inquirer

console = Console()


def display_instructions():
    """Display instructions for getting API credentials."""
    instructions = """
[bold cyan]How to Get YouTube API Credentials:[/bold cyan]

[yellow]Step 1:[/yellow] Go to [link=https://console.cloud.google.com/]Google Cloud Console[/link]
         (https://console.cloud.google.com/)

[yellow]Step 2:[/yellow] Create a new project or select an existing one
         • Click "Select a project" at the top
         • Click "New Project"
         • Give it a name (e.g., "YouTube CLI")
         • Click "Create"

[yellow]Step 3:[/yellow] Enable YouTube Data API v3
         • Click "Enable APIs and Services"
         • Search for "YouTube Data API v3"
         • Click on it and press "Enable"

[yellow]Step 4:[/yellow] Create OAuth 2.0 Credentials
         • Go to "Credentials" in the sidebar
         • Click "Create Credentials" → "OAuth client ID"
         • If prompted, configure consent screen first
         • Select "Desktop app" as application type
         • Give it a name (e.g., "YouTube CLI")
         • Click "Create"

[yellow]Step 5:[/yellow] Download JSON
         • A popup will show your credentials
         • Click "Download JSON"
         • This is your client_secrets.json file!
    """
    
    console.print(Panel(
        instructions,
        title="📋 Setup Instructions",
        border_style="cyan",
        box=box.ROUNDED
    ))


def paste_json_content():
    """Allow user to paste JSON content directly."""
    console.print("\n[cyan]Paste your client_secrets.json content below.[/cyan]")
    console.print("[dim]Tip: Copy the entire JSON content from the downloaded file[/dim]")
    console.print("[dim]Press Enter, paste content, then press Enter twice to finish:[/dim]\n")
    
    lines = []
    while True:
        try:
            line = input()
            if not line and lines:  # Empty line after content
                break
            lines.append(line)
        except EOFError:
            break
    
    json_content = '\n'.join(lines)
    
    # Validate JSON
    try:
        data = json.loads(json_content)
        
        # Check if it has the expected structure
        if 'installed' not in data and 'web' not in data:
            console.print("[red]❌ Invalid format. Expected 'installed' or 'web' key.[/red]")
            return None
        
        return json_content
    except json.JSONDecodeError as e:
        console.print(f"[red]❌ Invalid JSON: {e}[/red]")
        return None


def file_upload_option():
    """Allow user to provide file path."""
    console.print("\n[cyan]Enter the path to your client_secrets.json file:[/cyan]")
    console.print("[dim]Example: ~/Downloads/client_secrets.json[/dim]\n")
    
    file_path = Prompt.ask("File path")
    
    # Expand user path
    file_path = os.path.expanduser(file_path)
    
    if not os.path.exists(file_path):
        console.print(f"[red]❌ File not found: {file_path}[/red]")
        return None
    
    try:
        with open(file_path, 'r') as f:
            content = f.read()
            # Validate JSON
            json.loads(content)
            return content
    except json.JSONDecodeError as e:
        console.print(f"[red]❌ Invalid JSON file: {e}[/red]")
        return None
    except Exception as e:
        console.print(f"[red]❌ Error reading file: {e}[/red]")
        return None


def save_client_secrets(json_content):
    """Save the client secrets to file."""
    try:
        with open('client_secrets.json', 'w') as f:
            # Pretty print JSON
            data = json.loads(json_content)
            json.dump(data, f, indent=2)
        console.print("[green]✓ client_secrets.json saved successfully![/green]")
        return True
    except Exception as e:
        console.print(f"[red]❌ Error saving file: {e}[/red]")
        return False


def run_setup_wizard():
    """Run the first-time setup wizard."""
    console.clear()
    
    # Welcome message
    console.print(Panel.fit(
        "[bold white]Welcome to YouTube CLI! 🎬[/bold white]\n\n"
        "[cyan]Let's set up your YouTube API credentials.[/cyan]",
        border_style="cyan",
        box=box.DOUBLE
    ))
    
    console.print()
    
    # Show instructions
    display_instructions()
    
    console.print()
    
    # Ask if they have credentials ready
    ready = Confirm.ask("Do you have your credentials ready?", default=False)
    
    if not ready:
        console.print("\n[yellow]No problem! Follow the instructions above to get your credentials.[/yellow]")
        console.print("[yellow]Run the tool again when you're ready.[/yellow]\n")
        return False
    
    # Provide options for input
    console.print()
    questions = [
        inquirer.List('method',
                     message="How would you like to provide your credentials?",
                     choices=[
                         '📋 Paste JSON content directly',
                         '📁 Provide file path',
                         '🚫 Cancel setup'
                     ])
    ]
    
    answer = inquirer.prompt(questions)
    
    if not answer or '🚫 Cancel' in answer['method']:
        console.print("\n[yellow]Setup cancelled. Run the tool again when ready.[/yellow]\n")
        return False
    
    json_content = None
    
    if '📋 Paste' in answer['method']:
        json_content = paste_json_content()
    elif '📁 Provide' in answer['method']:
        json_content = file_upload_option()
    
    if json_content:
        if save_client_secrets(json_content):
            console.print("\n[green]✅ Setup complete! Starting YouTube CLI...[/green]\n")
            return True
    
    console.print("\n[red]Setup failed. Please try again.[/red]\n")
    return False


def check_and_run_setup():
    """Check if setup is needed and run wizard if necessary."""
    if not os.path.exists('client_secrets.json'):
        return run_setup_wizard()
    return True
