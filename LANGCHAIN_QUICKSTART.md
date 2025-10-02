# 🔗 LangChain Quick Start

Get started with the LangChain-powered Spreadsheet Agent in 2 minutes!

## What Changed?

Your agent is now **fully powered by LangChain**, giving you:
- ✅ Multiple LLM providers (OpenAI, Anthropic, and more)
- ✅ Advanced agent types (OpenAI Functions, ReAct)
- ✅ Streaming output
- ✅ Better tool integration
- ✅ More flexibility and control

## Quick Setup

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

This now includes:
- `langchain` - Core framework
- `langchain-openai` - OpenAI integration
- `langchain-anthropic` - Claude integration
- All other necessary packages

### 2. Set API Keys

```bash
# For OpenAI (GPT models)
export OPENAI_API_KEY='sk-...'

# For Anthropic (Claude models) - optional
export ANTHROPIC_API_KEY='sk-ant-...'
```

Or use `.env` file:
```bash
cp .env.example .env
# Edit .env with your keys
```

### 3. Run with LangChain

```bash
# Default: GPT-4 via LangChain
python main.py

# Or try Claude
python main.py --model claude-3-opus-20240229

# Or GPT-3.5 (faster)
python main.py --model gpt-3.5-turbo
```

## Examples

### Use GPT-4 (Default)

```bash
python main.py
```

```
📊 You: Load examples/sales_data.csv
🤖 Agent: [LangChain processes through OpenAI GPT-4...]
```

### Use Claude 3 Opus

```bash
export ANTHROPIC_API_KEY='sk-ant-...'
python main.py --model claude-3-opus-20240229
```

```
📊 You: Load examples/sales_data.csv
🤖 Agent: [LangChain processes through Anthropic Claude...]
```

### Use Streaming

```bash
python main.py --streaming
```

```
📊 You: Analyze sales data
🤖 Agent: [Real-time streaming output via LangChain callbacks...]
```

### Use ReAct Agent

```bash
python main.py --agent-type react
```

```
📊 You: Load and analyze sales.csv
🤖 Agent: [Uses LangChain ReAct pattern for reasoning...]
```

## Python API

### Basic Usage (LangChain)

```python
from agent import create_agent

# LangChain automatically handles everything
agent = create_agent(model_name="gpt-4")
result = agent.run("Load sales.csv and show top 5 products")
print(result['output'])
```

### Use Different Provider

```python
# Switch to Claude via LangChain
agent = create_agent(model_name="claude-3-opus-20240229")
result = agent.run("Analyze the data")
```

### Custom LangChain LLM

```python
from langchain_openai import ChatOpenAI
from agent import create_agent

# Create custom LangChain LLM
llm = ChatOpenAI(
    model="gpt-4",
    temperature=0.7,
    max_tokens=2000
)

# Use with agent
agent = create_agent(llm=llm)
```

### With Streaming

```python
agent = create_agent(
    model_name="gpt-4",
    streaming=True  # LangChain streaming callbacks
)

result = agent.run("Load and analyze sales.csv")
```

## Reports Agent with LangChain

```bash
# Use Claude with reports
python reports_agent.py --model claude-3-opus-20240229

# Stream output
python reports_agent.py --streaming

# Use ReAct agent
python reports_agent.py --agent-type react
```

## Try LangChain Examples

We've included a comprehensive examples file:

```bash
python langchain_examples.py
```

This demonstrates:
- Different LLM providers via LangChain
- Agent types (Functions vs ReAct)
- Streaming output
- Custom configurations
- Multi-provider comparisons

## Key Benefits

### 1. Provider Flexibility
```bash
# OpenAI
python main.py --model gpt-4

# Anthropic
python main.py --model claude-3-opus-20240229

# Same code, different providers!
```

### 2. Agent Types
```bash
# OpenAI Functions (best for GPT)
python main.py --agent-type openai-functions

# ReAct (universal)
python main.py --agent-type react
```

### 3. Advanced Features
```bash
# Streaming
python main.py --streaming

# Custom temperature
python main.py --temperature 0.7

# All together
python main.py --model claude-3-opus-20240229 --streaming --agent-type react
```

## What's Different?

### Before (Direct OpenAI):
- ❌ Locked to OpenAI
- ❌ Limited agent types
- ❌ No streaming
- ❌ Hard to customize

### After (LangChain):
- ✅ Any LLM provider
- ✅ Multiple agent types
- ✅ Streaming support
- ✅ Highly customizable
- ✅ LangChain ecosystem access

## CLI Options

```bash
python main.py --help
```

New LangChain-specific options:
- `--model` - Any LangChain-supported model
- `--agent-type` - openai-functions or react
- `--streaming` - Enable streaming callbacks
- `--temperature` - 0 (deterministic) to 1 (creative)

## Next Steps

1. **Try different models**: Test GPT-4, Claude, GPT-3.5
2. **Experiment with streaming**: See real-time processing
3. **Test agent types**: Compare Functions vs ReAct
4. **Read full guide**: See [LANGCHAIN_INTEGRATION.md](LANGCHAIN_INTEGRATION.md)
5. **Run examples**: `python langchain_examples.py`

## Troubleshooting

### "Module not found: langchain_anthropic"

```bash
pip install langchain-anthropic
```

### "API key not found"

```bash
# Make sure you've set the right key
export OPENAI_API_KEY='sk-...'
# or
export ANTHROPIC_API_KEY='sk-ant-...'
```

### "Agent type not supported"

- Use `openai-functions` for OpenAI GPT models
- Use `react` for other models like Claude

## Resources

- **Full LangChain Guide**: [LANGCHAIN_INTEGRATION.md](LANGCHAIN_INTEGRATION.md)
- **Examples**: `langchain_examples.py`
- **LangChain Docs**: https://python.langchain.com/

---

**Your agent is now powered by LangChain! 🔗**

Enjoy multi-LLM support, advanced features, and flexible agent types! ✨
