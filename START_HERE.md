# 🚀 START HERE

## Get Running in 3 Steps (60 seconds)

### Step 1: Install (30 seconds)
```bash
cd /Users/saalik/Documents/Projects/Agentnomics/sqldemo
pip install -r requirements.txt
```

### Step 2: Set API Key (15 seconds)
```bash
export OPENAI_API_KEY='sk-your-key-here'
```

### Step 3: Run (15 seconds)
```bash
python reports_agent.py
```

Then type: **`1`** (loads first report)

**Done! 🎉**

---

## What You Just Installed

✅ **LangChain-powered AI agent** that analyzes spreadsheets
✅ **26+ business reports** ready to query
✅ **Multi-LLM support** (GPT-4, Claude, GPT-3.5)
✅ **Natural language interface** - just ask questions!
✅ **⏱️ Automatic timing** - see how long each query takes
✅ **🔍 SQL display** - see the SQL queries being executed

---

## Try These Commands

Once the agent is running, type:

```
1                                    # Load first report
Show me the first 10 rows           # View data
Add Revenue as Quantity * UnitPrice  # Add column
Group by Product and sum Revenue     # Aggregate
Summarize top 5 products            # Get insights
```

---

## Use Different Models (LangChain)

**GPT-4 (default):**
```bash
python reports_agent.py
```

**GPT-3.5 (faster, cheaper):**
```bash
python reports_agent.py --model gpt-3.5-turbo
```

**Claude (if you have key):**
```bash
export ANTHROPIC_API_KEY='sk-ant-...'
python reports_agent.py --model claude-3-opus-20240229
```

**With streaming (see AI think):**
```bash
python reports_agent.py --streaming
```

---

## Your 26 Reports

The `reports/` folder has:
- **Sales data**: sales.csv, quotes.csv
- **Commissions**: commissions.csv
- **Pricing**: pricing_agreement.csv
- **Inventory**: Multiple manager CSVs
- **And more!**

Type `list` in the agent to see all.

---

## Quick Commands

| Command | What it does |
|---------|--------------|
| `1` | Load first report |
| `sales.csv` | Load specific file |
| `list` | Show all reports |
| `info` | Show current data info |
| `history` | See what you've done |
| `reset` | Start over with data |
| `clear` | Clear conversation |
| `help` | Show all commands |
| `exit` | Quit |

---

## Common Queries (Copy & Paste)

**Sales Analysis:**
```
Load sales.csv
Show rows where Quantity > 2
Group by Product and sum Quantity
```

**Commission Analysis:**
```
Load commissions.csv
Show rows where Commission $ > 10000
Group by Partner and sum Commission $
```

**Quick Stats:**
```
How many rows are there?
What columns exist?
Show me summary statistics
```

---

## Need Help?

**📖 Documentation:**
- [QUICKSTART.md](QUICKSTART.md) - Full quick start guide
- [LANGCHAIN_QUICKSTART.md](LANGCHAIN_QUICKSTART.md) - LangChain features
- [REPORTS_GUIDE.md](REPORTS_GUIDE.md) - Reports-specific guide
- [README.md](README.md) - Complete documentation

**💡 Examples:**
```bash
python langchain_examples.py         # See LangChain demos
python reports_agent.py --list       # List all reports
```

**❓ Troubleshooting:**
- API key error? → `export OPENAI_API_KEY='sk-...'`
- No spreadsheet? → Type `1` or `sales.csv` first
- Module error? → `pip install -r requirements.txt`

---

## What Makes This Special?

🔗 **Powered by LangChain**
- Use GPT-4, Claude, or any LLM
- Switch models with one command
- Advanced agent reasoning

🧠 **Smart AI Agent**
- Natural language queries
- Multi-step workflows
- Conversation memory

📊 **Business Ready**
- 26 real business reports
- Query, process, summarize
- Export results

---

## Next Steps

1. ✅ **You're running!** Keep exploring
2. 📊 **Try different reports:** Type `list` to see all
3. 🔗 **Try different models:** See [LANGCHAIN_QUICKSTART.md](LANGCHAIN_QUICKSTART.md)
4. 📚 **Learn more:** See [REPORTS_GUIDE.md](REPORTS_GUIDE.md)

---

**You're all set! Happy analyzing!** 🎉📊

*For detailed setup and advanced features, see [QUICKSTART.md](QUICKSTART.md)*
