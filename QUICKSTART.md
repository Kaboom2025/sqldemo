# ⚡ Quick Start Guide

Get your LangChain-powered Spreadsheet Agent running in **3 steps**!

---

## Step 1: Install Dependencies (30 seconds)

```bash
# Navigate to project folder
cd /Users/saalik/Documents/Projects/Agentnomics/sqldemo

# Install all LangChain dependencies
pip install -r requirements.txt
```

**What this installs:**
- LangChain framework
- OpenAI integration (GPT-4, GPT-3.5)
- Anthropic integration (Claude)
- Data processing tools (pandas)

---

## Step 2: Set Your API Key (15 seconds)

**Option A: Environment Variable (Quick)**
```bash
export OPENAI_API_KEY='sk-your-key-here'
```

**Option B: Create .env file (Permanent)**
```bash
# Copy template
cp .env.example .env

# Edit .env and add your key
nano .env
# or
open .env
```

Inside `.env`:
```bash
OPENAI_API_KEY=sk-your-actual-key-here
```

**Optional: Add Claude support**
```bash
ANTHROPIC_API_KEY=sk-ant-your-key-here
```

---

## Step 3: Run the Agent (15 seconds)

**🎯 For Reports (Recommended if you have reports/ folder):**
```bash
python reports_agent.py
```

Then type:
```
📊 You: 1
```
(This loads the first report automatically)

**📊 For General Use:**
```bash
python main.py
```

Then type:
```
📊 You: Load examples/sales_data.csv
```

**That's it! You're running!** 🎉

---

---

## ✨ Using LangChain Features

### Use Different LLM Models

**GPT-4 (default - most capable):**
```bash
python reports_agent.py --model gpt-4
```

**GPT-3.5 (faster, cheaper):**
```bash
python reports_agent.py --model gpt-3.5-turbo
```

**Claude (requires ANTHROPIC_API_KEY):**
```bash
export ANTHROPIC_API_KEY='sk-ant-...'
python reports_agent.py --model claude-3-opus-20240229
```

### Enable Streaming (see AI think in real-time)

```bash
python reports_agent.py --streaming
```

### Use ReAct Agent (better reasoning)

```bash
python reports_agent.py --agent-type react
```

---

## 🎯 Your First Commands

### Complete Workflow (Copy & Paste)

**In Reports Agent:**
```
1
Show me the first 10 rows
Add a Revenue column as Quantity * UnitPrice
Group by Product and sum Revenue
Show top 5 products by Revenue
```

**In General Agent:**
```
Load examples/sales_data.csv
Add a Profit column as Revenue - Cost
Show rows where Profit > 5000
Summarize the top 10 results
```

---

## 📋 Common Tasks (Copy & Paste)

### Sales Analysis
```
Load sales.csv
Add Revenue as Quantity * UnitPrice
Group by StoreType and sum Revenue
Summarize which store type performs best
```

### Commission Analysis
```
Load commissions.csv
Show rows where Commission $ > 10000
Group by Partner and sum Commission $
Show top 10
```

### Product Performance
```
Load sales.csv
Group by Product and count TransactionID
Sort by count descending
Summarize most popular products
```

---

## 🆘 Troubleshooting

| Problem | Solution |
|---------|----------|
| **API key not found** | `export OPENAI_API_KEY='sk-...'` or create `.env` file |
| **No spreadsheet loaded** | Load a file first: type `1` or `sales.csv` |
| **Want to start over** | Type `reset` (data) or `clear` (conversation) |
| **Column not found** | Type `info` to see available columns |
| **Module not found** | Run `pip install -r requirements.txt` |

---

## 🎓 What You Can Do

**Natural Language Commands:**
- "Show rows where Sales > 1000"
- "Add a Profit column as Revenue - Cost"
- "Group by Region and sum Sales"
- "Summarize the top 10 customers"

**LangChain Features:**
- Switch models: `--model claude-3-opus-20240229`
- Stream output: `--streaming`
- Agent types: `--agent-type react`

**Reports Agent:**
- Type a number (1-26) to load reports
- Type `list` to see all reports
- Type `history` to see operations

---

## 📚 Next Steps

**Learn More:**
- 🔗 **LangChain Features**: [LANGCHAIN_QUICKSTART.md](LANGCHAIN_QUICKSTART.md)
- 📊 **Reports Guide**: [REPORTS_GUIDE.md](REPORTS_GUIDE.md)
- 📖 **Full Docs**: [README.md](README.md)

**Try Examples:**
```bash
python langchain_examples.py          # LangChain demos
python reports_agent.py --list        # See all 26 reports
jupyter notebook examples/            # Jupyter notebooks
```

---

## ✅ Quick Reference

**Start the agent:**
```bash
python reports_agent.py              # For reports/ folder
python main.py                       # For any CSV/Excel
```

**Use different models:**
```bash
--model gpt-4                        # Most capable
--model gpt-3.5-turbo               # Faster, cheaper
--model claude-3-opus-20240229      # Anthropic Claude
```

**LangChain options:**
```bash
--streaming                          # Real-time output
--agent-type react                   # Better reasoning
--temperature 0.7                    # More creative
--verbose                            # Debug mode
```

**You're ready! Start analyzing with AI!** 🚀📊
