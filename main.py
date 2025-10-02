#!/usr/bin/env python3
"""
Spreadsheet Agent CLI
Interactive command-line interface for the Spreadsheet Agent.
"""

import os
import sys
import argparse
from typing import Optional
from agent import create_agent
from tools import spreadsheet_state
from dotenv import load_dotenv

# Load .env file if it exists
load_dotenv()


def print_banner():
    """Print welcome banner."""
    banner = """
╔═══════════════════════════════════════════════════════════╗
║       📊 SPREADSHEET AGENT powered by LangChain 🔗       ║
║                                                           ║
║  Multi-LLM Support: GPT-4, Claude, and more via LangChain║
╚═══════════════════════════════════════════════════════════╝
"""
    print(banner)


def print_help():
    """Print available commands."""
    help_text = """
Available Commands:
  - Type your natural language request to interact with spreadsheets
  - 'help' or '?' : Show this help message
  - 'info' : Show current spreadsheet information
  - 'history' : Show operation history
  - 'reset' : Reset spreadsheet to original state
  - 'clear' : Clear conversation memory
  - 'exit' or 'quit' : Exit the program

Example Requests:
  - "Load the file sales_data.csv"
  - "Show rows where Sales > 1000"
  - "Add a Profit column as Revenue - Cost"
  - "Group by Region and sum Sales"
  - "Summarize the top 5 results"

Performance:
  ⏱️  Execution time is shown after each query
  Use --no-timing flag to disable timing display
"""
    print(help_text)


def print_info():
    """Print current spreadsheet info."""
    print("\n" + "="*60)
    print(spreadsheet_state.get_info())
    print("="*60)


def print_history():
    """Print operation history."""
    print("\n" + "="*60)
    print("Operation History:")
    if not spreadsheet_state.history:
        print("  No operations yet.")
    else:
        for i, op in enumerate(spreadsheet_state.history, 1):
            print(f"  {i}. {op}")
    print("="*60)


def interactive_mode(agent, verbose: bool = True):
    """Run in interactive CLI mode."""
    print_banner()
    print("Type 'help' for available commands, 'exit' to quit.\n")

    while True:
        try:
            # Get user input
            user_input = input("📊 You: ").strip()

            if not user_input:
                continue

            # Handle special commands
            if user_input.lower() in ['exit', 'quit', 'q']:
                print("\n👋 Goodbye!")
                break

            elif user_input.lower() in ['help', '?']:
                print_help()
                continue

            elif user_input.lower() == 'info':
                print_info()
                continue

            elif user_input.lower() == 'history':
                print_history()
                continue

            elif user_input.lower() == 'reset':
                result = spreadsheet_state.reset()
                print(f"\n✅ {result}\n")
                continue

            elif user_input.lower() == 'clear':
                agent.reset_memory()
                print("\n✅ Conversation memory cleared.\n")
                continue

            # Run agent
            print(f"\n🤖 Agent: Processing...\n")

            result = agent.run(user_input)

            # Print response
            print("="*60)
            print(result['output'])
            print("="*60)

            # Print execution time
            if 'execution_time' in result:
                print(f"⏱️  Completed in {result['execution_time']:.2f} seconds\n")
            else:
                print()

            # Print intermediate steps if verbose
            if verbose and result.get('intermediate_steps'):
                print("\n[Debug] Intermediate Steps:")
                for i, (action, observation) in enumerate(result['intermediate_steps'], 1):
                    print(f"  Step {i}: {action.tool} - {action.tool_input}")

        except KeyboardInterrupt:
            print("\n\n👋 Goodbye!")
            break
        except Exception as e:
            print(f"\n❌ Error: {str(e)}\n")


def batch_mode(agent, commands: list, verbose: bool = False):
    """Run in batch mode with predefined commands."""
    print_banner()
    print("Running in batch mode...\n")

    for i, command in enumerate(commands, 1):
        print(f"\n{'='*60}")
        print(f"Command {i}: {command}")
        print('='*60)

        result = agent.run(command)
        print(result['output'])

    print(f"\n{'='*60}")
    print("Batch execution completed.")
    print('='*60)


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description="Spreadsheet Agent - Natural Language Interface for Spreadsheets"
    )
    parser.add_argument(
        '--model',
        type=str,
        default='gpt-4',
        help='LangChain LLM model (e.g., gpt-4, gpt-3.5-turbo, claude-3-opus-20240229)'
    )
    parser.add_argument(
        '--temperature',
        type=float,
        default=0,
        help='LLM temperature (default: 0, range: 0-1)'
    )
    parser.add_argument(
        '--verbose',
        action='store_true',
        help='Enable verbose output'
    )
    parser.add_argument(
        '--batch',
        nargs='+',
        help='Run in batch mode with commands'
    )
    parser.add_argument(
        '--api-key',
        type=str,
        help='API key for LLM provider (or set OPENAI_API_KEY/ANTHROPIC_API_KEY env variable)'
    )
    parser.add_argument(
        '--streaming',
        action='store_true',
        help='Enable streaming output (LangChain feature)'
    )
    parser.add_argument(
        '--agent-type',
        type=str,
        default='openai-functions',
        choices=['openai-functions', 'react'],
        help='LangChain agent type (default: openai-functions)'
    )
    parser.add_argument(
        '--no-timing',
        action='store_true',
        help='Disable execution time display'
    )

    args = parser.parse_args()

    # Get API key - support multiple providers
    api_key = args.api_key or os.getenv('OPENAI_API_KEY') or os.getenv('ANTHROPIC_API_KEY')
    if not api_key:
        print("❌ Error: API key not found.")
        print("   Set OPENAI_API_KEY or ANTHROPIC_API_KEY environment variable")
        print("   Or use --api-key argument")
        sys.exit(1)

    # Create LangChain-powered agent
    try:
        agent = create_agent(
            model_name=args.model,
            temperature=args.temperature,
            verbose=args.verbose,
            api_key=api_key,
            streaming=args.streaming,
            agent_type=args.agent_type
        )
    except Exception as e:
        print(f"❌ Error creating LangChain agent: {str(e)}")
        sys.exit(1)

    # Run in appropriate mode
    if args.batch:
        batch_mode(agent, args.batch, verbose=args.verbose)
    else:
        interactive_mode(agent, verbose=args.verbose)


if __name__ == "__main__":
    main()
