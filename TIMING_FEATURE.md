# ⏱️ Timing Feature

The Spreadsheet Agent now includes **automatic timing** to show how long each query takes!

## What's New

Every query now displays:
- ⏱️ **Execution time** in seconds
- Works in both interactive and batch modes
- Helps you understand performance

## How It Works

### Interactive Mode

```bash
python reports_agent.py
```

Example session:
```
📊 You: Load sales.csv

🤖 Agent: Processing...

============================================================
Loaded 24 rows and 7 columns from sales.csv
============================================================
⏱️  Completed in 2.34 seconds
```

### Batch Mode

```bash
python reports_agent.py --batch "1" "Show first 10 rows"
```

Output shows timing for each command AND total time:
```
Command 1: Load report
⏱️  2.15s

Command 2: Show first 10 rows
⏱️  1.82s

Batch execution completed.
⏱️  Total time: 3.97 seconds
```

## Performance Insights

**Typical Query Times:**

| Operation | Time (GPT-4) | Time (GPT-3.5) |
|-----------|-------------|----------------|
| Load file | 2-3s | 1-2s |
| Simple query | 3-5s | 2-3s |
| Add column | 3-6s | 2-4s |
| Group/aggregate | 4-7s | 3-5s |
| Complex multi-step | 8-15s | 5-10s |

**Pro Tip:** Use GPT-3.5 for faster responses on simple queries!

## CLI Options

### Show Timing (default)
```bash
python reports_agent.py
```

### Hide Timing
```bash
python reports_agent.py --no-timing
```

### Compare Model Speed
```bash
# GPT-4 (slower but more capable)
python reports_agent.py --model gpt-4

# GPT-3.5 (faster)
python reports_agent.py --model gpt-3.5-turbo
```

## Test Script

Run the timing test to see performance:

```bash
python test_timing.py
```

This runs 3 queries and shows timing for each.

## In Your Code

The timing is included in the result dictionary:

```python
from agent import create_agent

agent = create_agent()
result = agent.run("Load sales.csv")

print(f"Query took {result['execution_time']:.2f} seconds")
```

### Disable Timing in Code

```python
result = agent.run("Load sales.csv", show_timing=False)
```

## Why This Matters

**Optimize Your Workflow:**
- See which queries are slow
- Choose the right model for your task
- Understand agent performance
- Debug slow operations

**Model Selection:**
- GPT-4: Best for complex analysis (slower)
- GPT-3.5: Great for simple queries (2x faster)
- Claude: Alternative with different speed/quality tradeoff

## Examples

### Fast Query (GPT-3.5)
```bash
python reports_agent.py --model gpt-3.5-turbo
```
```
📊 You: 1
⏱️  Completed in 1.23 seconds  # Fast!
```

### Complex Query (GPT-4)
```bash
python reports_agent.py --model gpt-4
```
```
📊 You: Load sales.csv, add Revenue as Qty * Price, group by Product, summarize top 10
⏱️  Completed in 12.45 seconds  # Worth the wait for accuracy
```

### Batch with Total Time
```bash
python reports_agent.py --batch "1" "info" "Show first 5 rows" "Summarize"
```
```
⏱️  2.1s
⏱️  1.8s
⏱️  1.5s
⏱️  2.3s
⏱️  Total time: 7.70 seconds
```

## Tips for Speed

1. **Use GPT-3.5 for simple tasks**
   ```bash
   --model gpt-3.5-turbo
   ```

2. **Batch related queries**
   ```bash
   --batch "Load file" "Query 1" "Query 2"
   ```

3. **Use streaming for long queries**
   ```bash
   --streaming
   ```

4. **Enable verbose mode to see what's happening**
   ```bash
   --verbose
   ```

## Timing in Logs

When verbose mode is enabled, you also see:
- Tool execution time
- LLM response time
- Total agent time

```bash
python reports_agent.py --verbose
```

---

**The timing feature helps you build faster, smarter workflows!** ⏱️✨
