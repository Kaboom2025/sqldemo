#!/usr/bin/env python3
"""
LangChain Provider Examples
Demonstrates using different LLM providers through LangChain.
"""

import os
from agent import create_agent
from langchain_openai import ChatOpenAI
from langchain_anthropic import ChatAnthropic


def example_openai_gpt4():
    """Example: Using OpenAI GPT-4 via LangChain"""
    print("=" * 60)
    print("Example 1: OpenAI GPT-4 via LangChain")
    print("=" * 60)

    agent = create_agent(
        model_name="gpt-4",
        temperature=0,
        verbose=True
    )

    result = agent.run("Load examples/sales_data.csv and show first 5 rows")
    print(result['output'])


def example_openai_gpt35():
    """Example: Using OpenAI GPT-3.5-turbo via LangChain (faster, cheaper)"""
    print("\n" + "=" * 60)
    print("Example 2: OpenAI GPT-3.5-turbo via LangChain")
    print("=" * 60)

    agent = create_agent(
        model_name="gpt-3.5-turbo",
        temperature=0,
        verbose=True
    )

    result = agent.run("Load examples/sales_data.csv")
    print(result['output'])


def example_claude():
    """Example: Using Anthropic Claude via LangChain"""
    print("\n" + "=" * 60)
    print("Example 3: Anthropic Claude via LangChain")
    print("=" * 60)

    # Requires ANTHROPIC_API_KEY environment variable
    if not os.getenv('ANTHROPIC_API_KEY'):
        print("⚠️  ANTHROPIC_API_KEY not set. Skipping Claude example.")
        return

    agent = create_agent(
        model_name="claude-3-opus-20240229",  # or claude-3-sonnet-20240229
        temperature=0,
        verbose=True
    )

    result = agent.run("Load examples/sales_data.csv and summarize")
    print(result['output'])


def example_custom_langchain_llm():
    """Example: Using a custom pre-configured LangChain LLM"""
    print("\n" + "=" * 60)
    print("Example 4: Custom LangChain LLM Configuration")
    print("=" * 60)

    # Create a custom LangChain LLM with specific settings
    llm = ChatOpenAI(
        model="gpt-4",
        temperature=0.7,  # More creative
        max_tokens=2000,
        streaming=True
    )

    agent = create_agent(llm=llm, verbose=True)

    result = agent.run("Load examples/sales_data.csv")
    print(result['output'])


def example_react_agent():
    """Example: Using ReAct agent type instead of OpenAI Functions"""
    print("\n" + "=" * 60)
    print("Example 5: ReAct Agent (LangChain Agent Type)")
    print("=" * 60)

    agent = create_agent(
        model_name="gpt-4",
        agent_type="react",  # Uses ReAct reasoning pattern
        verbose=True
    )

    result = agent.run("Load examples/sales_data.csv and count rows")
    print(result['output'])


def example_streaming():
    """Example: Using streaming for real-time output"""
    print("\n" + "=" * 60)
    print("Example 6: Streaming Output via LangChain")
    print("=" * 60)

    agent = create_agent(
        model_name="gpt-4",
        streaming=True,  # Enable streaming callbacks
        verbose=True
    )

    result = agent.run("Load examples/sales_data.csv and describe the data")
    print("\n[Final Result]:", result['output'])


def example_multi_provider_comparison():
    """Example: Compare responses from different providers"""
    print("\n" + "=" * 60)
    print("Example 7: Multi-Provider Comparison")
    print("=" * 60)

    query = "Load examples/sales_data.csv and calculate total sales"

    # GPT-4
    print("\n--- GPT-4 Response ---")
    agent_gpt4 = create_agent(model_name="gpt-4", verbose=False)
    result_gpt4 = agent_gpt4.run(query)
    print(result_gpt4['output'])

    # GPT-3.5
    print("\n--- GPT-3.5-turbo Response ---")
    agent_gpt35 = create_agent(model_name="gpt-3.5-turbo", verbose=False)
    result_gpt35 = agent_gpt35.run(query)
    print(result_gpt35['output'])

    # Claude (if available)
    if os.getenv('ANTHROPIC_API_KEY'):
        print("\n--- Claude Response ---")
        agent_claude = create_agent(model_name="claude-3-opus-20240229", verbose=False)
        result_claude = agent_claude.run(query)
        print(result_claude['output'])


def example_langchain_with_custom_tools():
    """Example: Demonstrate LangChain's tool integration"""
    print("\n" + "=" * 60)
    print("Example 8: LangChain Tool Integration")
    print("=" * 60)

    agent = create_agent(model_name="gpt-4", verbose=True)

    # The agent will automatically use the right LangChain tools
    result = agent.run(
        """Load examples/sales_data.csv,
        add a Revenue column as Quantity * UnitPrice,
        group by Region and sum Revenue,
        and summarize the results"""
    )

    print("\n[Output]:", result['output'])
    print(f"\n[Tools used in {len(result.get('intermediate_steps', []))} steps]")


if __name__ == "__main__":
    print("\n🔗 LangChain Provider Examples\n")

    # Check for API keys
    if not os.getenv('OPENAI_API_KEY'):
        print("❌ OPENAI_API_KEY not set. Please set it to run these examples.")
        exit(1)

    # Run examples
    try:
        example_openai_gpt4()
        example_openai_gpt35()
        example_claude()
        example_custom_langchain_llm()
        example_react_agent()
        example_streaming()
        example_multi_provider_comparison()
        example_langchain_with_custom_tools()

    except Exception as e:
        print(f"\n❌ Error: {e}")

    print("\n✅ Examples completed!")
