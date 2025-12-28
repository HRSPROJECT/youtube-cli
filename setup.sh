#!/bin/bash

# YouTube CLI Setup Script
set -e  # Exit on error

echo "🎬 YouTube CLI - Setup Script"
echo "=================================="
echo ""

# Check if Python 3 is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.7+ first."
    echo "   Visit: https://www.python.org/downloads/"
    exit 1
fi

PYTHON_VERSION=$(python3 --version | cut -d' ' -f2 | cut -d'.' -f1-2)
echo "✓ Python found: $(python3 --version)"

# Check Python version is 3.7+
if [[ $(echo "$PYTHON_VERSION 3.7" | awk '{print ($1 >= $2)}') -eq 0 ]]; then
    echo "❌ Python 3.7 or higher is required. Found: $PYTHON_VERSION"
    exit 1
fi

echo ""

# Check if mpv is installed
if ! command -v mpv &> /dev/null; then
    echo "⚠️  mpv is not installed."
    if command -v brew &> /dev/null; then
        echo "   Installing mpv using Homebrew..."
        brew install mpv
    else
        echo "   ❌ Homebrew not found. Please install mpv manually:"
        echo "      macOS: brew install mpv"
        echo "      Linux: sudo apt install mpv"
        exit 1
    fi
else
    echo "✓ mpv found: $(mpv --version | head -n 1)"
fi

echo ""

# Create virtual environment
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
    echo "✓ Virtual environment created"
else
    echo "✓ Virtual environment already exists"
fi

echo ""

# Activate virtual environment and install
echo "📥 Installing dependencies..."
source venv/bin/activate
pip install --upgrade pip > /dev/null 2>&1
pip install -e .

if [ $? -eq 0 ]; then
    echo "✓ All dependencies installed successfully"
else
    echo "❌ Failed to install dependencies"
    exit 1
fi

echo ""

# Check for client_secrets.json
if [ ! -f "client_secrets.json" ]; then
    echo "⚠️  client_secrets.json not found"
    echo ""
    echo "📋 To complete setup:"
    echo "1. Go to https://console.cloud.google.com/"
    echo "2. Create a new project or select existing one"
    echo "3. Enable YouTube Data API v3"
    echo "4. Create OAuth2.0 credentials (Desktop app)"
    echo "5. Download JSON and save as 'client_secrets.json'"
    echo ""
    echo "See README.md for detailed instructions."
else
    echo "✓ client_secrets.json found"
fi

echo ""
echo "=================================="
echo "✅ Setup complete!"
echo ""
echo "To run YouTube CLI:"
echo "  Option 1: source venv/bin/activate && youtube"
echo "  Option 2: ./youtube"
echo "  Option 3: Add to PATH and run 'youtube' anywhere"
echo ""
echo "See README.md for usage instructions."

