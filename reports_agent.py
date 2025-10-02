#!/usr/bin/env python3
"""
Reports Agent - Specialized interface for working with reports folder
"""

import os
import sys
from agent import create_agent
from tools import spreadsheet_state
import argparse
from dotenv import load_dotenv

# Load .env file if it exists
load_dotenv()


# Define reports directory
REPORTS_DIR = os.path.join(os.path.dirname(__file__), 'reports')


def print_banner():
    """Print welcome banner for reports agent."""
    banner = """
╔═══════════════════════════════════════════════════════════╗
║     📊 REPORTS AGENT powered by LangChain 🔗             ║
║                                                           ║
║  Analyze 26+ Business Reports with Multi-LLM Support     ║
╚═══════════════════════════════════════════════════════════╝
"""
    print(banner)


def list_available_reports():
    """List all available CSV files in reports folder."""
    if not os.path.exists(REPORTS_DIR):
        return []

    csv_files = [f for f in os.listdir(REPORTS_DIR) if f.endswith('.csv')]
    return sorted(csv_files)


def print_available_reports():
    """Display available reports."""
    reports = list_available_reports()

    print("\n📁 Available Reports:")
    print("="*60)

    if not reports:
        print("  No CSV files found in reports folder")
        return

    for i, report in enumerate(reports, 1):
        file_path = os.path.join(REPORTS_DIR, report)
        size_mb = os.path.getsize(file_path) / (1024 * 1024)
        print(f"  {i:2d}. {report:<40} ({size_mb:.2f} MB)")

    print("="*60)


def get_report_path(filename_or_number):
    """
    Get full path to report file.

    Args:
        filename_or_number: Either a filename or a number from the list

    Returns:
        Full path to the report file
    """
    reports = list_available_reports()

    # If it's a number, get the file at that index
    if filename_or_number.isdigit():
        idx = int(filename_or_number) - 1
        if 0 <= idx < len(reports):
            return os.path.join(REPORTS_DIR, reports[idx])
        else:
            raise ValueError(f"Invalid report number: {filename_or_number}")

    # If it's a filename without path, add reports dir
    if not filename_or_number.startswith('/') and not filename_or_number.startswith('reports'):
        return os.path.join(REPORTS_DIR, filename_or_number)

    return filename_or_number


def interactive_mode(agent, verbose=True):
    """Run in interactive mode with reports-specific features."""
    print_banner()
    print_available_reports()

    print("\n💡 Quick Start:")
    print("  - Type a report number or name to load it (e.g., '1' or 'sales.csv')")
    print("  - Or use natural language: 'Load sales.csv'")
    print("  - Type 'list' to see available reports")
    print("  - Type 'help' for more commands, 'exit' to quit\n")

    while True:
        try:
            user_input = input("📊 You: ").strip()

            if not user_input:
                continue

            # Handle exit
            if user_input.lower() in ['exit', 'quit', 'q']:
                print("\n👋 Goodbye!")
                break

            # Handle list command
            if user_input.lower() == 'list':
                print_available_reports()
                continue

            # Handle help
            if user_input.lower() in ['help', '?']:
                print_help()
                continue

            # Handle info
            if user_input.lower() == 'info':
                print("\n" + "="*60)
                print(spreadsheet_state.get_info())
                print("="*60)
                continue

            # Handle history
            if user_input.lower() == 'history':
                print("\n" + "="*60)
                print("Operation History:")
                if not spreadsheet_state.history:
                    print("  No operations yet.")
                else:
                    for i, op in enumerate(spreadsheet_state.history, 1):
                        print(f"  {i}. {op}")
                print("="*60)
                continue

            # Handle reset
            if user_input.lower() == 'reset':
                result = spreadsheet_state.reset()
                print(f"\n✅ {result}\n")
                continue

            # Handle clear
            if user_input.lower() == 'clear':
                agent.reset_memory()
                print("\n✅ Conversation memory cleared.\n")
                continue

            # Quick load: if input is just a number or filename, load it
            if user_input.isdigit() or (user_input.endswith('.csv') and ' ' not in user_input):
                try:
                    report_path = get_report_path(user_input)
                    user_input = f"Load the file {report_path}"
                except ValueError as e:
                    print(f"\n❌ {str(e)}\n")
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


def print_help():
    """Print help information."""
    help_text = """
╔═══════════════════════════════════════════════════════════╗
║                    REPORTS AGENT HELP                     ║
╚═══════════════════════════════════════════════════════════╝

Quick Commands:
  - Type a number (e.g., '1') to load that report
  - Type a filename (e.g., 'sales.csv') to load it
  - 'list' - Show all available reports
  - 'info' - Show current spreadsheet information
  - 'history' - Show operation history
  - 'reset' - Reset to original data
  - 'clear' - Clear conversation memory
  - 'help' or '?' - Show this help
  - 'exit' or 'quit' - Exit

Natural Language Examples:
  - "Load sales.csv and show me the first 10 rows"
  - "What columns are in the commissions data?"
  - "Show me transactions over $1000"
  - "Group by Product and sum Quantity"
  - "Add a Total column as Quantity * UnitPrice"
  - "Calculate average commission by Partner"
  - "Summarize the top 10 customers by revenue"
  - "Filter for transactions in 2023 only"

Report-Specific Examples:
  - Sales Analysis: "Load sales.csv, group by StoreType and sum Quantity"
  - Commission Analysis: "Load commissions.csv, show me the top 10 partners by Commission $"
  - Inventory: "Load Cisco_Inventory_Manager.csv and summarize stock levels"

Multi-Step Workflows:
  - "Load sales.csv, add a Revenue column as Quantity * UnitPrice,
     then group by Product and sum Revenue"
  - "Load commissions.csv, filter for Commission $ > 10000,
     then show top 5 by Commission $"
"""
    print(help_text)


def batch_mode(agent, commands, verbose=False):
    """Run in batch mode."""
    print_banner()
    print("Running in batch mode...\n")

    total_time = 0

    for i, command in enumerate(commands, 1):
        # Handle quick file references
        if command.isdigit() or (command.endswith('.csv') and ' ' not in command):
            try:
                report_path = get_report_path(command)
                command = f"Load the file {report_path}"
            except ValueError as e:
                print(f"\n❌ {str(e)}\n")
                continue

        print(f"\n{'='*60}")
        print(f"Command {i}: {command}")
        print('='*60)

        result = agent.run(command)
        print(result['output'])

        if 'execution_time' in result:
            print(f"⏱️  {result['execution_time']:.2f}s")
            total_time += result['execution_time']

    print(f"\n{'='*60}")
    print("Batch execution completed.")
    if total_time > 0:
        print(f"⏱️  Total time: {total_time:.2f} seconds")
    print('='*60)


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description="Reports Agent - Analyze business reports with AI"
    )
    parser.add_argument(
        '--model',
        type=str,
        default='gpt-4',
        help='OpenAI model to use (default: gpt-4)'
    )
    parser.add_argument(
        '--temperature',
        type=float,
        default=0,
        help='LLM temperature (default: 0)'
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
        help='OpenAI API key (or set OPENAI_API_KEY env variable)'
    )
    parser.add_argument(
        '--list',
        action='store_true',
        help='List available reports and exit'
    )
    parser.add_argument(
        '--no-timing',
        action='store_true',
        help='Disable execution time display'
    )

    args = parser.parse_args()

    # Handle list command
    if args.list:
        print_banner()
        print_available_reports()
        return

    # Get API key
    api_key = args.api_key or os.getenv('OPENAI_API_KEY')
    if not api_key:
        print("❌ Error: OpenAI API key not found.")
        print("   Set OPENAI_API_KEY environment variable or use --api-key argument.")
        sys.exit(1)

    # Create agent
    try:
        agent = create_agent(
            model_name=args.model,
            temperature=args.temperature,
            verbose=args.verbose,
            api_key=api_key
        )
    except Exception as e:
        print(f"❌ Error creating agent: {str(e)}")
        sys.exit(1)

    # Run in appropriate mode
    if args.batch:
        batch_mode(agent, args.batch, verbose=args.verbose)
    else:
        interactive_mode(agent, verbose=args.verbose)


if __name__ == "__main__":
    main()
