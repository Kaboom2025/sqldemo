#!/usr/bin/env python3
"""
Test script to demonstrate SQL query display feature
"""

from agent import create_agent
from dotenv import load_dotenv

load_dotenv()

print("🔍 Testing SQL Query Display Feature\n")
print("="*70)

# Create agent (using faster model for demo)
agent = create_agent(model_name="gpt-3.5-turbo", verbose=False)

# Test 1: Load data
print("\n📊 Test 1: Load spreadsheet")
print("-"*70)
result = agent.run("Load examples/sales_data.csv", show_timing=False)
print(result['output'])

# Test 2: Filter query
print("\n📊 Test 2: Filter rows (shows SQL WHERE)")
print("-"*70)
result = agent.run("Show rows where Sales > 1500", show_timing=False)
print(result['output'])

# Test 3: Add calculated column
print("\n📊 Test 3: Add calculated column (shows SQL ALTER TABLE)")
print("-"*70)
result = agent.run("Add a Profit column as Revenue - Cost", show_timing=False)
print(result['output'])

# Test 4: Group by aggregation
print("\n📊 Test 4: Group by (shows SQL GROUP BY)")
print("-"*70)
result = agent.run("Group by Region and sum Sales", show_timing=False)
print(result['output'])

# Test 5: Combined query
print("\n📊 Test 5: Sort and limit (shows SQL ORDER BY and LIMIT)")
print("-"*70)
# Reset first
from tools import spreadsheet_state
spreadsheet_state.load_spreadsheet('examples/sales_data.csv')

result = agent.run("Show top 5 rows sorted by Revenue descending", show_timing=False)
print(result['output'])

print("\n" + "="*70)
print("✅ SQL Display Test Complete!")
print("\nNotice how each operation shows its SQL equivalent! 🔍")
print("\nThis helps you:")
print("  • Understand what the agent is doing")
print("  • Learn SQL through natural language")
print("  • Debug and verify operations")
print("  • Copy SQL for other databases")
print("="*70)
