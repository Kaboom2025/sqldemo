# 🔗 LangChain Integration Guide

This Spreadsheet Agent is fully powered by **LangChain**, providing flexibility to use different LLM providers, agent types, and advanced features.

## What is LangChain?

LangChain is a framework for building applications with Large Language Models (LLMs). It provides:
- **LLM Provider Abstraction** - Easily switch between OpenAI, Anthropic, Google, etc.
- **Agent Framework** - Sophisticated reasoning and tool use
- **Memory Systems** - Maintain conversation context
- **Tool Integration** - Seamless function calling
- **Callbacks & Streaming** - Real-time output and monitoring

## Supported LLM Providers

### ✅ OpenAI (GPT Models)

```python
from agent import create_agent

# GPT-4 (most capable)
agent = create_agent(model_name="gpt-4")

# GPT-3.5-turbo (faster, cheaper)
agent = create_agent(model_name="gpt-3.5-turbo")
```

**CLI:**
```bash
python main.py --model gpt-4
python main.py --model gpt-3.5-turbo
```

### ✅ Anthropic (Claude Models)

```python
# Claude 3 Opus (most capable)
agent = create_agent(model_name="claude-3-opus-20240229")

# Claude 3 Sonnet (balanced)
agent = create_agent(model_name="claude-3-sonnet-20240229")
```

**CLI:**
```bash
export ANTHROPIC_API_KEY='your-key'
python main.py --model claude-3-opus-20240229
```

### 🔄 Custom LangChain LLM

```python
from langchain_openai import ChatOpenAI
from agent import create_agent

# Create custom LangChain LLM
llm = ChatOpenAI(
    model="gpt-4",
    temperature=0.7,
    max_tokens=2000,
    streaming=True
)

# Use with agent
agent = create_agent(llm=llm)
```

## LangChain Agent Types

### 1. OpenAI Functions Agent (Default)

Best for GPT-3.5/4. Uses native function calling.

```python
agent = create_agent(
    model_name="gpt-4",
    agent_type="openai-functions"
)
```

**CLI:**
```bash
python main.py --agent-type openai-functions
```

### 2. ReAct Agent

Universal agent type. Works with any LLM (including Claude).

```python
agent = create_agent(
    model_name="claude-3-opus-20240229",
    agent_type="react"
)
```

**CLI:**
```bash
python main.py --agent-type react --model claude-3-opus-20240229
```

## LangChain Features

### 🔄 Streaming Output

Get real-time responses via LangChain callbacks:

```python
agent = create_agent(
    model_name="gpt-4",
    streaming=True
)
```

**CLI:**
```bash
python main.py --streaming
```

### 🧠 Conversation Memory

LangChain automatically manages conversation context:

```python
agent = create_agent(model_name="gpt-4")

# First query
agent.run("Load sales.csv")

# Context is maintained
agent.run("Show me the top 10 products")  # Agent remembers sales.csv

# Clear memory when needed
agent.reset_memory()
```

### 🛠️ LangChain Tools

The agent uses LangChain's `BaseTool` for all operations:

```python
from tools import get_tools

tools = get_tools()
# Returns LangChain-compatible tools:
# - LoadSpreadsheetTool
# - QuerySpreadsheetTool
# - ProcessSpreadsheetTool
# - SummarizeResultsTool
# - GetSpreadsheetInfoTool
```

### 📊 Callbacks & Monitoring

```python
from langchain.callbacks import StreamingStdOutCallbackHandler

agent = create_agent(
    model_name="gpt-4",
    streaming=True  # Enables callback
)

# Or add custom callbacks
from agent import SpreadsheetAgent
from langchain.callbacks import StdOutCallbackHandler

custom_agent = SpreadsheetAgent(
    model_name="gpt-4",
    verbose=True
)
# Callbacks are automatically configured
```

## Environment Setup

### Multiple Provider Keys

```bash
# .env file
OPENAI_API_KEY=sk-...
ANTHROPIC_API_KEY=sk-ant-...
GOOGLE_API_KEY=...  # Optional
COHERE_API_KEY=...  # Optional
```

### Configuration

```bash
# Agent settings
DEFAULT_MODEL=gpt-4
TEMPERATURE=0
AGENT_TYPE=openai-functions
STREAMING=false
VERBOSE=true
```

## Usage Examples

### Example 1: Basic LangChain Usage

```python
from agent import create_agent

# Create agent with LangChain
agent = create_agent(model_name="gpt-4")

# LangChain handles the tool calling
result = agent.run("Load sales.csv and show top 5 products by revenue")
print(result['output'])
```

### Example 2: Multi-Provider

```python
# Try GPT-4
agent_gpt = create_agent(model_name="gpt-4")
result_gpt = agent_gpt.run("Analyze sales.csv")

# Try Claude
agent_claude = create_agent(model_name="claude-3-opus-20240229")
result_claude = agent_claude.run("Analyze sales.csv")

# Compare outputs
print("GPT-4:", result_gpt['output'])
print("Claude:", result_claude['output'])
```

### Example 3: Streaming

```python
agent = create_agent(
    model_name="gpt-4",
    streaming=True,
    verbose=True
)

# Watch LangChain process in real-time
result = agent.run("""
Load sales.csv,
add Revenue column as Quantity * UnitPrice,
group by Product and sum Revenue,
summarize the top 10
""")
```

### Example 4: Custom LangChain Configuration

```python
from langchain_openai import ChatOpenAI
from langchain.callbacks import StdOutCallbackHandler
from agent import create_agent

# Create fully customized LangChain LLM
llm = ChatOpenAI(
    model="gpt-4",
    temperature=0.5,
    max_tokens=3000,
    model_kwargs={
        "top_p": 0.9,
        "frequency_penalty": 0.1
    },
    streaming=True,
    callbacks=[StdOutCallbackHandler()]
)

# Use with agent
agent = create_agent(llm=llm, verbose=True)
```

### Example 5: ReAct Agent with Claude

```python
# ReAct works great with Claude
agent = create_agent(
    model_name="claude-3-opus-20240229",
    agent_type="react",  # Better for Claude
    temperature=0,
    verbose=True
)

result = agent.run("Load and analyze commissions.csv")
```

## CLI Examples

### Using Different Models

```bash
# GPT-4
python main.py --model gpt-4

# GPT-3.5 (faster)
python main.py --model gpt-3.5-turbo

# Claude 3 Opus
export ANTHROPIC_API_KEY='sk-ant-...'
python main.py --model claude-3-opus-20240229

# Claude 3 Sonnet
python main.py --model claude-3-sonnet-20240229
```

### Using Different Agent Types

```bash
# OpenAI Functions (best for GPT)
python main.py --agent-type openai-functions

# ReAct (universal, works with any LLM)
python main.py --agent-type react
```

### Advanced Options

```bash
# Streaming + verbose
python main.py --streaming --verbose

# Custom temperature
python main.py --temperature 0.7

# Batch mode with Claude
python main.py --model claude-3-opus-20240229 \
  --batch "Load sales.csv" "Show top 10 products"
```

## Reports Agent with LangChain

The Reports Agent also supports all LangChain features:

```bash
# Use Claude with Reports Agent
python reports_agent.py --model claude-3-opus-20240229

# Stream output
python reports_agent.py --streaming

# ReAct agent
python reports_agent.py --agent-type react
```

## Advantages of LangChain Integration

### 1. **Provider Flexibility**
- Easily switch between OpenAI, Anthropic, Google, etc.
- No code changes needed - just change model name

### 2. **Advanced Features**
- Streaming output
- Conversation memory
- Callback systems
- Tool integration

### 3. **Agent Sophistication**
- Multiple agent types (Functions, ReAct)
- Better reasoning capabilities
- Error handling and retries

### 4. **Ecosystem Integration**
- Works with LangSmith for debugging
- Compatible with LangServe for deployment
- Integrates with LangChain tools

### 5. **Future-Proof**
- Easy to add new providers
- LangChain handles API changes
- Community-driven updates

## Troubleshooting

### Issue: "Provider not found"

```bash
# Install provider package
pip install langchain-anthropic  # For Claude
pip install langchain-google-genai  # For Gemini
```

### Issue: "API key not found"

```bash
# Set the right key for your provider
export OPENAI_API_KEY='...'        # For GPT
export ANTHROPIC_API_KEY='...'     # For Claude
export GOOGLE_API_KEY='...'        # For Gemini
```

### Issue: "Agent type not supported"

Use `openai-functions` for OpenAI models, `react` for others:

```python
# For GPT
agent = create_agent(model_name="gpt-4", agent_type="openai-functions")

# For Claude
agent = create_agent(model_name="claude-3-opus-20240229", agent_type="react")
```

## Best Practices

### 1. **Choose the Right Model**
- GPT-4: Most capable, best for complex tasks
- GPT-3.5: Faster, cheaper, good for simple tasks
- Claude 3 Opus: Strong reasoning, great for analysis
- Claude 3 Sonnet: Balanced performance/cost

### 2. **Use Appropriate Agent Type**
- OpenAI Functions: Best for GPT-3.5/4
- ReAct: Universal, works with any LLM

### 3. **Temperature Settings**
- 0: Deterministic, consistent results
- 0.5: Balanced creativity
- 1.0: Maximum creativity

### 4. **Memory Management**
- Use `agent.reset_memory()` between unrelated tasks
- Memory helps maintain context within a session

## Next Steps

1. **Install providers**: `pip install langchain-anthropic`
2. **Set API keys**: Update `.env` file
3. **Try examples**: Run `python langchain_examples.py`
4. **Experiment**: Test different models and agent types

## Resources

- **LangChain Docs**: https://python.langchain.com/
- **OpenAI Models**: https://platform.openai.com/docs/models
- **Anthropic Claude**: https://www.anthropic.com/claude
- **Example Code**: See `langchain_examples.py`

---

**Your agent is now powered by LangChain! 🔗✨**

Switch between providers, use advanced features, and build sophisticated AI workflows with ease.
