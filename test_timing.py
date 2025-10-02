#!/usr/bin/env python3
"""
Quick test script to demonstrate timing feature
"""

from agent import create_agent
from dotenv import load_dotenv

load_dotenv()

print("🔗 Testing LangChain Agent with Timing\n")

# Create agent
agent = create_agent(model_name="gpt-3.5-turbo", verbose=True)

# Test 1: Simple query
print("\n" + "="*60)
print("Test 1: Load spreadsheet")
print("="*60)
result = agent.run("Load examples/sales_data.csv")
print(result['output'])
print(f"\n⏱️  Time: {result.get('execution_time', 0):.2f}s")

# Test 2: Query
print("\n" + "="*60)
print("Test 2: Query data")
print("="*60)
result = agent.run("Show me the first 5 rows")
print(result['output'])
print(f"\n⏱️  Time: {result.get('execution_time', 0):.2f}s")

# Test 3: Processing
print("\n" + "="*60)
print("Test 3: Add calculated column")
print("="*60)
result = agent.run("Add a Profit column as Revenue - Cost")
print(result['output'])
print(f"\n⏱️  Time: {result.get('execution_time', 0):.2f}s")

print("\n✅ Timing test complete!")
