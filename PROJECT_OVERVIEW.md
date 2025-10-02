# 📊 Spreadsheet Agent - Project Overview

## What You Have

A complete **LangChain-powered AI agent** that analyzes spreadsheets using natural language.

### ✨ Key Features

1. **Reports Agent** (`reports_agent.py`) - Specialized for your 26+ business reports
2. **General Agent** (`main.py`) - Works with any CSV/Excel file
3. **5 AI Tools** - Query, Process, Summarize, Load, Info
4. **Multiple Interfaces** - CLI, Batch mode, Python API, Jupyter notebooks
5. **Conversation Memory** - Agent remembers context across queries
6. **Smart Processing** - Add columns, aggregate, filter, sort, transform data

---

## 🚀 Quick Start (60 seconds)

```bash
# 1. Install
pip install -r requirements.txt

# 2. Set API key
export OPENAI_API_KEY='sk-...'

# 3. Run
python reports_agent.py

# 4. Try it
📊 You: 1
📊 You: Show me the first 10 rows
```

**That's it!** See [QUICKSTART.md](QUICKSTART.md) for more.

---

## 📁 Project Structure

```
sqldemo/
├── 🎯 CORE FILES
│   ├── reports_agent.py        # Reports-focused interface ⭐ START HERE
│   ├── main.py                 # General-purpose interface
│   ├── agent.py                # LangChain agent logic
│   └── tools.py                # 5 specialized tools
│
├── 📚 DOCUMENTATION
│   ├── QUICKSTART.md           # 60-second setup guide
│   ├── REPORTS_GUIDE.md        # Detailed reports usage
│   ├── README.md               # Full documentation
│   └── PROJECT_OVERVIEW.md     # This file
│
├── 📊 DATA
│   ├── reports/                # 26 business CSV files (yours)
│   └── examples/               # Sample data + 4 notebooks
│
├── 🧪 TESTING
│   └── tests/test_tools.py     # Unit tests
│
└── 🔧 CONFIG
    ├── requirements.txt        # Python dependencies
    ├── .env.example           # API key template
    ├── .gitignore             # Git exclusions
    └── analyze_reports.sh     # Quick launcher script
```

---

## 🎯 Your 26 Business Reports

Located in `reports/` folder:

**Sales & Revenue:**
- sales.csv (16.2 KB)
- quotes.csv (3.5 MB) - Largest file
- quotes_part.csv (68.6 KB)

**Commissions & Rebates:**
- commissions.csv (214.4 KB)
- rebate_agreement.csv (18.2 KB)
- rebate_details.csv (78.1 KB)
- rebate_margins.csv (32.4 KB)

**Pricing:**
- pricing_agreement.csv (141.9 KB)

**Supply Chain:**
- Cisco_supply_chain.csv (27.6 KB)
- Various supplier files (Foxconn, Solectron, etc.)

**Inventory & Warehouse:**
- Multiple *_Inventory_Manager.csv files
- Multiple *_Warehouse_Manager.csv files

**Other:**
- split_components.csv, hugo.csv, mckesson.csv, etc.

**Full list:** Run `python reports_agent.py --list`

---

## 💡 What Can You Do?

### Business Analysis Examples

**Sales Performance:**
```
📊 Load sales.csv and show top 10 products by revenue
📊 Group by StoreType and calculate average transaction value
📊 Analyze sales trends by month
```

**Commission Analysis:**
```
📊 Load commissions.csv
📊 Show top 10 partners by total commission
📊 Calculate average commission rate by business group
```

**Inventory Management:**
```
📊 Load Cisco_Inventory_Manager.csv
📊 Show items with low stock levels
📊 Compare inventory across warehouses
```

**Pricing Strategy:**
```
📊 Load pricing_agreement.csv
📊 Find highest margin products
📊 Compare pricing across customer segments
```

### Technical Capabilities

- ✅ Filter rows by conditions
- ✅ Select specific columns
- ✅ Sort and rank data
- ✅ Add calculated columns
- ✅ Group by and aggregate (sum, mean, count, etc.)
- ✅ Join/merge operations (planned)
- ✅ Natural language summaries
- ✅ Multi-step workflows
- ✅ Conversation context

---

## 🎮 How to Use

### Option 1: Reports Agent (Recommended)

```bash
python reports_agent.py
```

**Benefits:**
- Fast: Type "1" to load first report
- Lists all 26 reports on startup
- Optimized for business analysis
- Built-in quick commands

**Perfect for:** Analyzing your business reports

### Option 2: General Agent

```bash
python main.py
```

**Benefits:**
- Works with any file path
- Flexible for custom workflows
- Good for ad-hoc analysis

**Perfect for:** One-off files, custom datasets

### Option 3: Python API

```python
from agent import create_agent

agent = create_agent()
result = agent.run("Load sales.csv and summarize")
print(result['output'])
```

**Perfect for:** Integration, automation, scripts

### Option 4: Jupyter Notebooks

See `examples/` folder for 4 ready-to-use notebooks.

**Perfect for:** Interactive exploration, sharing analysis

---

## 📖 Documentation Guide

**Just getting started?**
→ Read [QUICKSTART.md](QUICKSTART.md)

**Want to analyze reports?**
→ Read [REPORTS_GUIDE.md](REPORTS_GUIDE.md)

**Need full reference?**
→ Read [README.md](README.md)

**Want examples?**
→ Check `examples/*.ipynb`

---

## 🔧 Technical Stack

- **LangChain** - Agent framework
- **OpenAI GPT-4** - Language model
- **Pandas** - Data processing
- **Python 3.9+** - Runtime

**Dependencies:** See `requirements.txt`

---

## 🎯 Common Workflows

### 1. Quick Data Exploration
```
1. python reports_agent.py
2. Type: 1 (load first report)
3. Type: Show me the first 10 rows
4. Type: info (see columns and stats)
```

### 2. Revenue Analysis
```
1. Load sales.csv
2. Add Revenue column as Quantity * UnitPrice
3. Group by Product and sum Revenue
4. Show top 10 by Revenue
5. Summarize findings
```

### 3. Commission Breakdown
```
1. Load commissions.csv
2. Group by Partner and sum Commission $
3. Filter for Commission $ > 10000
4. Show results sorted descending
```

### 4. Comparative Analysis
```
1. Load file A
2. Analyze and note findings
3. Type: reset
4. Load file B
5. Compare with previous findings
```

---

## 🆘 Troubleshooting

**Problem:** "No spreadsheet loaded"
**Solution:** Load a file first - type "1", "sales.csv", or "Load ..."

**Problem:** "OpenAI API key not found"
**Solution:** `export OPENAI_API_KEY='sk-...'` or create `.env` file

**Problem:** Column not found error
**Solution:** Type `info` to see exact column names, use them exactly

**Problem:** Large file is slow
**Solution:** Filter data first, or use smaller sample

**Problem:** Want to start fresh
**Solution:** Type `reset` (data) or `clear` (conversation)

---

## 🧪 Testing

Run unit tests:
```bash
python -m pytest tests/
# or
python tests/test_tools.py
```

---

## 📊 Example Queries

**Simple:**
- "Show first 10 rows"
- "How many rows are there?"
- "What columns exist?"

**Filtering:**
- "Show rows where Sales > 1000"
- "Filter for Product == 'Widget A'"
- "Only show 2023 data"

**Aggregation:**
- "Group by Region and sum Revenue"
- "Calculate average price by category"
- "Count transactions per customer"

**Transformation:**
- "Add Profit column as Revenue - Cost"
- "Add Margin as (Revenue - Cost) / Revenue * 100"
- "Convert Date to datetime format"

**Analysis:**
- "Summarize top 10 customers"
- "Explain sales trends"
- "Write a brief report of key insights"

---

## 🚀 Next Steps

1. **Run it:** `python reports_agent.py`
2. **Try a report:** Type `1` or `sales.csv`
3. **Explore:** Ask questions in natural language
4. **Learn:** Read REPORTS_GUIDE.md for advanced examples
5. **Customize:** Modify tools.py to add your own tools

---

## 📞 Getting Help

- **Quick Reference:** See QUICKSTART.md
- **Reports Guide:** See REPORTS_GUIDE.md
- **Full Docs:** See README.md
- **Examples:** See examples/*.ipynb

---

## ✅ Quick Health Check

Run this to verify everything works:

```bash
# Check dependencies
pip install -r requirements.txt

# Check API key
echo $OPENAI_API_KEY

# List reports
python reports_agent.py --list

# Run test (optional)
python tests/test_tools.py
```

---

## 🎉 You're Ready!

Everything is set up and working. Your spreadsheet agent is ready to analyze your 26 business reports with AI.

**Start now:**
```bash
python reports_agent.py
```

Then type `1` and start asking questions! 📊✨
