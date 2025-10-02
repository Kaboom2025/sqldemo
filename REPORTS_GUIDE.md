# 📊 Reports Agent Guide

Quick reference for analyzing business reports in the `reports/` folder.

## Quick Start

```bash
# Interactive mode with all reports
python reports_agent.py

# List available reports
python reports_agent.py --list

# Batch mode
python reports_agent.py --batch "1" "Show first 10 rows" "Group by Product and sum Quantity"
```

## Available Reports (30 files)

Your `reports/` folder contains:
- **Sales Data**: `sales.csv`, `quotes.csv`, `quotes_part.csv`
- **Commission Data**: `commissions.csv`, `rebate_agreement.csv`, `rebate_details.csv`, `rebate_margins.csv`
- **Pricing**: `pricing_agreement.csv`
- **Supply Chain**: Various supplier/manager CSV files (Cisco, Foxconn, Solectron, etc.)
- **Inventory**: Warehouse and inventory manager files
- **Other**: `split_components.csv`, and more

## Quick Commands

### Load a Report
```
📊 You: 1                          # Load first report by number
📊 You: sales.csv                  # Load by filename
📊 You: Load commissions.csv       # Load with natural language
```

### Instant Analysis
```
📊 You: Load sales.csv and show me rows where Quantity > 2
📊 You: Load commissions.csv and summarize the top 10 partners
📊 You: 3                          # Load report #3
📊 You: Show me all unique products
```

## Example Workflows

### 1. Sales Analysis
```
📊 You: 1                                           # Load sales.csv
📊 You: Add a Revenue column as Quantity * UnitPrice
📊 You: Group by StoreType and sum Revenue
📊 You: Summarize which store type generates most revenue
```

### 2. Commission Analysis
```
📊 You: Load commissions.csv
📊 You: Show rows where Commission $ > 10000
📊 You: Group by Partner and sum Commission $
📊 You: Show me the top 10 partners by total commission
```

### 3. Product Performance
```
📊 You: sales.csv
📊 You: Group by Product and count TransactionID
📊 You: Sort by count descending
📊 You: Summarize the most popular products
```

### 4. Time-Based Analysis
```
📊 You: Load sales.csv
📊 You: Show rows from April 2025
📊 You: Group by Product and sum Quantity
📊 You: Summarize April sales trends
```

### 5. Multi-Report Analysis
```
📊 You: Load pricing_agreement.csv
📊 You: Show unique products and their pricing
📊 You: reset                      # Reset to load a new file
📊 You: Load sales.csv
📊 You: Compare with pricing data
```

## Common Use Cases

### Financial Analysis
```
- "Calculate total revenue by store"
- "Find transactions with highest margins"
- "Show commission breakdown by rep type"
- "Analyze rebate patterns by quarter"
```

### Inventory Management
```
- "Load Cisco_Inventory_Manager.csv and show low stock items"
- "Compare inventory levels across warehouses"
- "Calculate reorder quantities needed"
```

### Sales Performance
```
- "Top 10 customers by transaction volume"
- "Average order value by store type"
- "Product mix analysis by region"
- "Identify highest-value transactions"
```

### Supply Chain
```
- "Load Cisco_supply_chain.csv and analyze lead times"
- "Compare procurement across suppliers"
- "Identify bottlenecks in fulfillment"
```

## Special Commands

- `list` - Show all 30 available reports
- `info` - Current spreadsheet details
- `history` - See all operations performed
- `reset` - Reset to original data
- `clear` - Clear conversation memory
- `help` - Show detailed help

## Advanced Features

### Chain Multiple Operations
```
📊 You: Load sales.csv, add Revenue as Quantity * UnitPrice,
        filter for Revenue > 1000, group by Product and sum Revenue,
        then summarize the top 5 products
```

### Data Transformation
```
📊 You: Load commissions.csv
📊 You: Add a NetProfit column as Commission $ - Ext. Cost * 0.1
📊 You: Group by Business Group and calculate mean NetProfit
📊 You: Show results sorted by NetProfit descending
```

### Custom Calculations
```
📊 You: Add a Margin column as (Revenue - Cost) / Revenue * 100
📊 You: Add a GrowthRate column as (Current - Previous) / Previous * 100
📊 You: Calculate moving average of sales
```

## Tips for Best Results

1. **Be Specific**: Instead of "analyze this", say "group by Product and sum Revenue"

2. **Chain Operations**: You can request multiple steps in one message

3. **Use Column Names**: Reference actual column names from the data

4. **Ask for Summaries**: End with "summarize" for natural language insights

5. **Check Structure First**: Use "show first 5 rows" to understand data structure

## File Size Reference

Large files (may take longer to process):
- `quotes.csv` - 3.6 MB
- `commissions.csv` - 219 KB
- `pricing_agreement.csv` - 145 KB

Medium files:
- `sales.csv`, `rebate_details.csv`, `quotes_part.csv`

Small files:
- Most supplier/manager CSV files (5-30 KB)

## Command-Line Options

```bash
# Use different model
python reports_agent.py --model gpt-3.5-turbo

# Enable verbose mode (see all agent steps)
python reports_agent.py --verbose

# Set API key via command line
python reports_agent.py --api-key sk-...

# Batch processing
python reports_agent.py --batch "sales.csv" "Group by Product" "Summarize"
```

## Troubleshooting

**Issue**: "No spreadsheet loaded"
**Solution**: Load a file first with a number, filename, or "Load..." command

**Issue**: Column not found
**Solution**: Use `info` to see available columns, match names exactly

**Issue**: Processing very slow
**Solution**: Large files (like quotes.csv) may take time; try filtering first

**Issue**: Want to start fresh
**Solution**: Use `reset` for data or `clear` for conversation memory

## Quick Examples by Report

### sales.csv
```
- "Show transactions over $1000"
- "Which products sell best?"
- "Average quantity per transaction"
```

### commissions.csv
```
- "Top earning partners this month"
- "Commission breakdown by rep type"
- "Calculate total commission cost"
```

### pricing_agreement.csv
```
- "Show all active pricing agreements"
- "Compare pricing across products"
- "Find highest margin products"
```

### Inventory files
```
- "Which items need reordering?"
- "Compare stock levels by warehouse"
- "Calculate total inventory value"
```

---

**Ready to start?** Just run:
```bash
python reports_agent.py
```

Type a number (1-30) to load any report and start analyzing! 🚀
