"""YouTube OAuth2 authentication module."""

import os
import pickle
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from rich.console import Console

import config

console = Console()


def get_authenticated_service():
    """
    Authenticate user and return YouTube API service.
    
    Returns:
        Resource: Authenticated YouTube API service object
    """
    config.ensure_app_dir()
    
    creds = None
    
    # Check if token file exists
    if config.TOKEN_FILE.exists():
        try:
            with open(config.TOKEN_FILE, 'rb') as token:
                creds = pickle.load(token)
        except Exception as e:
            console.print(f"[yellow]Warning: Could not load saved credentials: {e}[/yellow]")
            creds = None
    
    # If no valid credentials, authenticate
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            try:
                console.print("[cyan]Refreshing access token...[/cyan]")
                creds.refresh(Request())
            except Exception as e:
                console.print(f"[yellow]Could not refresh token: {e}[/yellow]")
                creds = None
        
        if not creds:
            # Check if client secrets file exists
            if not os.path.exists(config.CLIENT_SECRETS_FILE):
                console.print("[red]Error: client_secrets.json not found![/red]")
                console.print("\n[yellow]To use this tool, you need to:[/yellow]")
                console.print("1. Go to https://console.cloud.google.com/")
                console.print("2. Create a new project or select existing one")
                console.print("3. Enable YouTube Data API v3")
                console.print("4. Create OAuth 2.0 credentials (Desktop app)")
                console.print("5. Download the JSON file and save as 'client_secrets.json' in this directory")
                console.print(f"\n[cyan]Current directory: {os.getcwd()}[/cyan]")
                raise FileNotFoundError("client_secrets.json not found")
            
            console.print("[cyan]Starting authentication flow...[/cyan]")
            console.print("[yellow]A browser window will open for you to authorize the app.[/yellow]")
            
            flow = InstalledAppFlow.from_client_secrets_file(
                config.CLIENT_SECRETS_FILE,
                config.SCOPES
            )
            creds = flow.run_local_server(port=0)
        
        # Save credentials for future use
        try:
            with open(config.TOKEN_FILE, 'wb') as token:
                pickle.dump(creds, token)
            console.print("[green]✓ Authentication successful![/green]")
        except Exception as e:
            console.print(f"[yellow]Warning: Could not save credentials: {e}[/yellow]")
    
    # Build and return service
    return build(config.API_SERVICE_NAME, config.API_VERSION, credentials=creds)


def check_authentication():
    """
    Check if user is authenticated.
    
    Returns:
        bool: True if authenticated, False otherwise
    """
    return config.TOKEN_FILE.exists()


def logout():
    """Remove stored credentials."""
    try:
        if config.TOKEN_FILE.exists():
            config.TOKEN_FILE.unlink()
            console.print("[green]✓ Logged out successfully![/green]")
        else:
            console.print("[yellow]No credentials found.[/yellow]")
    except Exception as e:
        console.print(f"[red]Error during logout: {e}[/red]")
