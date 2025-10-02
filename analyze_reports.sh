#!/bin/bash

# Quick launcher for Reports Agent

echo "🚀 Starting Reports Agent..."
echo ""

# Check if Python is available
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 not found. Please install Python 3."
    exit 1
fi

# Check if OPENAI_API_KEY is set
if [ -z "$OPENAI_API_KEY" ]; then
    echo "⚠️  Warning: OPENAI_API_KEY not set in environment"
    echo "   Set it with: export OPENAI_API_KEY='your-key-here'"
    echo "   Or create a .env file"
    echo ""
fi

# Get directory of this script
DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"

# Run the reports agent
python3 "$DIR/reports_agent.py" "$@"
