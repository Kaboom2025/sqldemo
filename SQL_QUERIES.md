# 🔍 SQL Query Display Feature

Your Spreadsheet Agent now shows **SQL-like queries** for every operation!

## What's New

When you run queries, the agent now displays the equivalent SQL operation:

### Example 1: Filtering Data

**Your query:**
```
Show rows where Sales > 1000
```

**Agent shows:**
```
🔍 Query executed:
SELECT * FROM data
WHERE Sales > 1000

Query returned 15 rows:
...
```

### Example 2: Adding Calculated Column

**Your query:**
```
Add a Profit column as Revenue - Cost
```

**Agent shows:**
```
🔍 SQL equivalent:
ALTER TABLE data ADD COLUMN Profit AS (Revenue - Cost)

Successfully added column 'Profit'...
```

### Example 3: Group By Aggregation

**Your query:**
```
Group by Product and sum Sales
```

**Agent shows:**
```
🔍 SQL equivalent:
SELECT Product, SUM(Sales) as Sales_sum
FROM data
GROUP BY Product

Grouped by 'Product' with sum of 'Sales':
...
```

## Supported SQL Operations

| Operation | SQL Shown |
|-----------|-----------|
| **Filter** | `SELECT * FROM data WHERE condition` |
| **Select columns** | `SELECT col1, col2 FROM data` |
| **Sort** | `SELECT * FROM data ORDER BY col ASC/DESC` |
| **Limit** | `SELECT * FROM data LIMIT n` |
| **Add column** | `ALTER TABLE data ADD COLUMN name AS (formula)` |
| **Group by** | `SELECT col, AGG(val) FROM data GROUP BY col` |

## Why This Helps

**Learn SQL:**
- See how natural language maps to SQL
- Understand database operations
- Build SQL knowledge while using the agent

**Debug queries:**
- Verify the agent understood correctly
- Check what operation is running
- Troubleshoot unexpected results

**Documentation:**
- Copy SQL for other tools
- Share queries with team
- Create database scripts

## Examples

### Complex Query

**Natural language:**
```
Load sales.csv, show rows where Quantity > 2, sort by Revenue descending, show top 10
```

**SQL displayed:**
```
🔍 Query executed:
SELECT * FROM data
WHERE Quantity > 2
ORDER BY Revenue DESC
LIMIT 10
```

### Multi-step Processing

**Step 1:** Add column
```
🔍 SQL equivalent:
ALTER TABLE data ADD COLUMN Total AS (Quantity * Price)
```

**Step 2:** Group by
```
🔍 SQL equivalent:
SELECT Category, SUM(Total) as Total_sum
FROM data
GROUP BY Category
```

## Try It Now

```bash
python reports_agent.py
```

Then try these queries to see SQL output:

```
1
Show rows where Sales > 1000
Add Revenue as Quantity * UnitPrice
Group by Product and sum Revenue
```

Each will show the SQL equivalent!

## Understanding the Output

### SELECT queries
```sql
SELECT * FROM data           -- Get all columns
SELECT col1, col2 FROM data  -- Get specific columns
WHERE condition              -- Filter rows
ORDER BY col ASC/DESC       -- Sort results
LIMIT n                      -- Limit results
```

### ALTER TABLE
```sql
ALTER TABLE data ADD COLUMN name AS (formula)
-- Adds a calculated column
```

### GROUP BY
```sql
SELECT group_col, AGG(value_col)
FROM data
GROUP BY group_col
-- Aggregates data by groups
```

## Advanced Examples

### Sales Analysis
```
📊 You: Load sales.csv
📊 You: Show rows where StoreType == 'Convenience Store'

🔍 Query executed:
SELECT * FROM data
WHERE StoreType == 'Convenience Store'

Query returned 12 rows...
```

### Commission Calculation
```
📊 You: Add NetCommission as Commission $ - (Ext. Cost * 0.05)

🔍 SQL equivalent:
ALTER TABLE data ADD COLUMN NetCommission AS (Commission $ - (Ext. Cost * 0.05))

Successfully added column 'NetCommission'...
```

### Aggregation Report
```
📊 You: Group by Partner and sum Commission $

🔍 SQL equivalent:
SELECT Partner, SUM(Commission $) as Commission $_sum
FROM data
GROUP BY Partner

Grouped by 'Partner' with sum of 'Commission $':
...
```

## Benefits

✅ **Educational** - Learn SQL through natural language
✅ **Transparent** - See exactly what's happening
✅ **Debuggable** - Verify operations are correct
✅ **Portable** - Copy SQL for other databases

## Notes

- SQL shown is **equivalent** to pandas operations
- Actual execution uses pandas (not SQL)
- SQL syntax is simplified for clarity
- Works with all agent features (timing, streaming, etc.)

---

**Now you can see the SQL behind every operation!** 🔍✨

*The agent translates natural language → SQL → pandas operations*
