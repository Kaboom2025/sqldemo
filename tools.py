"""
Spreadsheet Agent Tools
Defines tools for querying, processing, and summarizing spreadsheet data.
"""

import pandas as pd
from typing import Optional, Dict, Any
from langchain.tools import BaseTool
from pydantic import BaseModel, Field
import io
import sys


class SpreadsheetState:
    """Maintains the current state of the spreadsheet in memory."""

    def __init__(self):
        self.df: Optional[pd.DataFrame] = None
        self.original_df: Optional[pd.DataFrame] = None
        self.history: list = []

    def load_spreadsheet(self, file_path: str):
        """Load a spreadsheet from file."""
        if file_path.endswith('.csv'):
            self.df = pd.read_csv(file_path)
        elif file_path.endswith(('.xlsx', '.xls')):
            self.df = pd.read_excel(file_path)
        else:
            raise ValueError(f"Unsupported file format: {file_path}")

        self.original_df = self.df.copy()
        self.history.append(f"Loaded spreadsheet: {file_path}")
        return f"Loaded {len(self.df)} rows and {len(self.df.columns)} columns from {file_path}"

    def reset(self):
        """Reset to original state."""
        if self.original_df is not None:
            self.df = self.original_df.copy()
            self.history.append("Reset to original state")
            return "Spreadsheet reset to original state"
        return "No spreadsheet loaded"

    def get_info(self) -> str:
        """Get current spreadsheet information."""
        if self.df is None:
            return "No spreadsheet loaded"

        info = f"""
Current Spreadsheet Info:
- Rows: {len(self.df)}
- Columns: {len(self.df.columns)}
- Column names: {', '.join(self.df.columns.tolist())}
- Memory usage: {self.df.memory_usage(deep=True).sum() / 1024:.2f} KB
"""
        return info.strip()


# Global state instance
spreadsheet_state = SpreadsheetState()


class QuerySpreadsheetInput(BaseModel):
    """Input schema for QuerySpreadsheet tool."""
    query: str = Field(description="Natural language query or pandas-style query string to filter/select data")


class QuerySpreadsheetTool(BaseTool):
    """Tool for querying spreadsheet data using natural language or pandas queries."""

    name: str = "query_spreadsheet"
    description: str = """
    Query and filter spreadsheet data. Use this tool to:
    - Filter rows based on conditions (e.g., "Sales > 1000")
    - Select specific columns
    - Sort data
    - Get specific row ranges

    Input should be a natural language description or a pandas query.
    Examples:
    - "show rows where Sales > 1000"
    - "filter for Year == 2023"
    - "get top 10 rows sorted by Revenue descending"
    - "select columns: Name, Sales, Profit"
    """
    args_schema: type[BaseModel] = QuerySpreadsheetInput

    def _run(self, query: str) -> str:
        """Execute the query."""
        if spreadsheet_state.df is None:
            return "Error: No spreadsheet loaded. Please load a spreadsheet first."

        try:
            print("\n" + "="*80)
            print("🔍 SQL QUERY INPUT:")
            print("="*80)
            print(f"Natural Language Query: {query}")
            print("="*80 + "\n")

            df = spreadsheet_state.df
            result_df = df.copy()
            operations = []  # Track operations for SQL-like output

            # Parse natural language queries
            query_lower = query.lower()

            # Handle column selection
            if "select columns:" in query_lower or "select column:" in query_lower:
                cols_part = query.split(":", 1)[1].strip()
                columns = [c.strip() for c in cols_part.split(",")]
                result_df = result_df[columns]
                operations.append(f"SELECT {', '.join(columns)} FROM data")

            # Handle filtering
            elif "where" in query_lower or "filter" in query_lower:
                # Extract condition
                condition = query
                for keyword in ["where", "filter for", "rows where"]:
                    if keyword in query_lower:
                        condition = query.split(keyword, 1)[1].strip()
                        break

                # Try to evaluate as pandas query
                try:
                    result_df = result_df.query(condition)
                    operations.append(f"WHERE {condition}")
                except Exception as e:
                    return f"Error parsing query condition: {e}\nTry using pandas query syntax."

            # Handle sorting
            if "sort" in query_lower:
                if "descending" in query_lower or "desc" in query_lower:
                    ascending = False
                    order = "DESC"
                else:
                    ascending = True
                    order = "ASC"

                # Extract column name
                for col in df.columns:
                    if col.lower() in query_lower:
                        result_df = result_df.sort_values(by=col, ascending=ascending)
                        operations.append(f"ORDER BY {col} {order}")
                        break

            # Handle top N
            if "top" in query_lower:
                import re
                match = re.search(r'top (\d+)', query_lower)
                if match:
                    n = int(match.group(1))
                    result_df = result_df.head(n)
                    operations.append(f"LIMIT {n}")

            # Log the operation
            spreadsheet_state.history.append(f"Query: {query}")

            # Format output with SQL-like query
            output = ""

            # Show SQL-like query if operations were tracked
            sql_query = ""
            if operations:
                sql_query = "SELECT * FROM data"
                for op in operations:
                    if op.startswith("SELECT"):
                        sql_query = op
                    else:
                        sql_query += f"\n{op}"
                output += f"🔍 Query executed:\n{sql_query}\n\n"

            if len(result_df) == 0:
                result_output = output + "Query returned 0 rows."
            else:
                output += f"Query returned {len(result_df)} rows:\n\n"
                output += result_df.to_string(index=False, max_rows=20)

                if len(result_df) > 20:
                    output += f"\n\n... ({len(result_df) - 20} more rows)"
                result_output = output

            # Print SQL query and response
            print("\n" + "="*80)
            print("🔍 SQL QUERY EXECUTED:")
            print("="*80)
            if sql_query:
                print(sql_query)
            else:
                print("No SQL equivalent generated")
            print("="*80 + "\n")

            print("\n" + "="*80)
            print("📊 SQL QUERY RESPONSE:")
            print("="*80)
            print(f"Rows returned: {len(result_df)}")
            if len(result_df) > 0:
                print("\nData preview:")
                print(result_df.to_string(index=False, max_rows=10))
                if len(result_df) > 10:
                    print(f"\n... ({len(result_df) - 10} more rows)")
            print("="*80 + "\n")

            return result_output

        except Exception as e:
            return f"Error executing query: {str(e)}"

    async def _arun(self, query: str) -> str:
        """Async version."""
        return self._run(query)


class ProcessSpreadsheetInput(BaseModel):
    """Input schema for ProcessSpreadsheet tool."""
    operation: str = Field(description="Description of the processing/transformation operation to perform")


class ProcessSpreadsheetTool(BaseTool):
    """Tool for processing and transforming spreadsheet data."""

    name: str = "process_spreadsheet"
    description: str = """
    Process and transform spreadsheet data. Use this tool to:
    - Add new columns with calculations
    - Modify existing columns
    - Aggregate data (group by, sum, mean, etc.)
    - Clean/normalize values
    - Compute metrics

    The changes persist in the current session.

    Examples:
    - "add a Profit column calculated as Revenue - Cost"
    - "group by Category and sum Sales"
    - "normalize the Price column to 0-1 range"
    - "convert Date column to datetime format"
    - "calculate mean Sales by Region"
    """
    args_schema: type[BaseModel] = ProcessSpreadsheetInput

    def _run(self, operation: str) -> str:
        """Execute the processing operation."""
        if spreadsheet_state.df is None:
            return "Error: No spreadsheet loaded. Please load a spreadsheet first."

        try:
            print("\n" + "="*80)
            print("🔧 PROCESSING OPERATION INPUT:")
            print("="*80)
            print(f"Operation: {operation}")
            print("="*80 + "\n")

            df = spreadsheet_state.df
            operation_lower = operation.lower()
            sql_output = ""  # Track SQL-like representation

            # Handle adding calculated columns
            if "add" in operation_lower and "column" in operation_lower:
                # Extract column name and formula
                import re

                # Pattern: "add [a] ColumnName column [calculated/computed as] formula"
                match = re.search(r'add (?:a |an )?(\w+) column.*?(?:as|calculated as|computed as|=)\s*(.+)', operation, re.IGNORECASE)

                if match:
                    col_name = match.group(1)
                    formula = match.group(2).strip()

                    # Replace column names in formula
                    for col in df.columns:
                        formula = formula.replace(col, f"df['{col}']")

                    # Evaluate formula
                    try:
                        df[col_name] = eval(formula)
                        spreadsheet_state.df = df
                        spreadsheet_state.history.append(f"Added column: {col_name} = {formula}")

                        # Show SQL-like ALTER TABLE
                        original_formula = match.group(2).strip()
                        sql_output = f"🔍 SQL equivalent:\nALTER TABLE data ADD COLUMN {col_name} AS ({original_formula})\n\n"

                        result_text = sql_output + f"Successfully added column '{col_name}'. Current columns: {', '.join(df.columns.tolist())}"

                        # Print SQL query and response
                        print("\n" + "="*80)
                        print("🔧 SQL OPERATION EXECUTED:")
                        print("="*80)
                        print(f"ALTER TABLE data ADD COLUMN {col_name} AS ({original_formula})")
                        print("="*80 + "\n")

                        print("\n" + "="*80)
                        print("📊 OPERATION RESPONSE:")
                        print("="*80)
                        print(f"Column '{col_name}' added successfully")
                        print(f"Current columns: {', '.join(df.columns.tolist())}")
                        print(f"Sample values (first 5 rows):")
                        print(df[[col_name]].head().to_string(index=False))
                        print("="*80 + "\n")

                        return result_text
                    except Exception as e:
                        return f"Error evaluating formula: {e}"
                else:
                    return "Could not parse column addition. Please use format: 'add ColumnName column as formula'"

            # Handle groupby aggregations
            elif "group by" in operation_lower or "groupby" in operation_lower:
                import re

                # Extract group column and aggregation
                match = re.search(r'group by (\w+)(?: and)? (\w+)?\s*(.+)?', operation, re.IGNORECASE)

                if match:
                    group_col = match.group(1)
                    agg_func = "sum"  # default

                    # Determine aggregation function
                    if "sum" in operation_lower:
                        agg_func = "sum"
                    elif "mean" in operation_lower or "average" in operation_lower:
                        agg_func = "mean"
                    elif "count" in operation_lower:
                        agg_func = "count"
                    elif "max" in operation_lower:
                        agg_func = "max"
                    elif "min" in operation_lower:
                        agg_func = "min"

                    # Find which column to aggregate
                    agg_col = None
                    for col in df.columns:
                        if col != group_col and col.lower() in operation_lower:
                            agg_col = col
                            break

                    if agg_col:
                        result = df.groupby(group_col)[agg_col].agg(agg_func).reset_index()
                        result.columns = [group_col, f"{agg_col}_{agg_func}"]

                        # Update state with grouped result
                        spreadsheet_state.df = result
                        spreadsheet_state.history.append(f"Grouped by {group_col}, {agg_func} of {agg_col}")

                        # Show SQL equivalent
                        sql_query = f"SELECT {group_col}, {agg_func.upper()}({agg_col}) as {agg_col}_{agg_func}\nFROM data\nGROUP BY {group_col}"
                        sql_output = f"🔍 SQL equivalent:\n{sql_query}\n\n"

                        # Print SQL query and response
                        print("\n" + "="*80)
                        print("🔧 SQL OPERATION EXECUTED:")
                        print("="*80)
                        print(sql_query)
                        print("="*80 + "\n")

                        print("\n" + "="*80)
                        print("📊 OPERATION RESPONSE:")
                        print("="*80)
                        print(f"Rows returned: {len(result)}")
                        print("\nGrouped data:")
                        print(result.to_string(index=False))
                        print("="*80 + "\n")

                        output = sql_output + f"Grouped by '{group_col}' with {agg_func} of '{agg_col}':\n\n"
                        output += result.to_string(index=False)
                        return output
                    else:
                        result = df.groupby(group_col).agg(agg_func).reset_index()
                        spreadsheet_state.df = result
                        spreadsheet_state.history.append(f"Grouped by {group_col}, {agg_func}")

                        # Show SQL equivalent
                        sql_query = f"SELECT {group_col}, {agg_func.upper()}(*)\nFROM data\nGROUP BY {group_col}"
                        sql_output = f"🔍 SQL equivalent:\n{sql_query}\n\n"

                        # Print SQL query and response
                        print("\n" + "="*80)
                        print("🔧 SQL OPERATION EXECUTED:")
                        print("="*80)
                        print(sql_query)
                        print("="*80 + "\n")

                        print("\n" + "="*80)
                        print("📊 OPERATION RESPONSE:")
                        print("="*80)
                        print(f"Rows returned: {len(result)}")
                        print("\nGrouped data:")
                        print(result.to_string(index=False))
                        print("="*80 + "\n")

                        return sql_output + f"Grouped by '{group_col}':\n\n{result.to_string(index=False)}"

            # Handle normalization
            elif "normalize" in operation_lower:
                for col in df.columns:
                    if col.lower() in operation_lower:
                        min_val = df[col].min()
                        max_val = df[col].max()
                        df[col] = (df[col] - min_val) / (max_val - min_val)
                        spreadsheet_state.df = df
                        spreadsheet_state.history.append(f"Normalized column: {col}")
                        return f"Normalized column '{col}' to 0-1 range"

            # Handle datetime conversion
            elif "datetime" in operation_lower or "to_datetime" in operation_lower:
                for col in df.columns:
                    if col.lower() in operation_lower:
                        df[col] = pd.to_datetime(df[col])
                        spreadsheet_state.df = df
                        spreadsheet_state.history.append(f"Converted {col} to datetime")
                        return f"Converted column '{col}' to datetime format"

            return f"Could not parse operation: {operation}. Please be more specific."

        except Exception as e:
            return f"Error executing processing operation: {str(e)}"

    async def _arun(self, operation: str) -> str:
        """Async version."""
        return self._run(operation)


class SummarizeResultsInput(BaseModel):
    """Input schema for SummarizeResults tool."""
    instruction: str = Field(description="Instructions for how to summarize the current data")


class SummarizeResultsTool(BaseTool):
    """Tool for summarizing spreadsheet data in natural language."""

    name: str = "summarize_results"
    description: str = """
    Summarize the current spreadsheet data in natural language.
    Use this tool to create human-readable summaries, insights, or reports.

    Examples:
    - "summarize the top 5 results"
    - "explain what this data shows"
    - "write a brief report of key insights"
    - "describe the trends in this data"
    """
    args_schema: type[BaseModel] = SummarizeResultsInput

    def _run(self, instruction: str) -> str:
        """Generate a summary of the current data."""
        if spreadsheet_state.df is None:
            return "Error: No spreadsheet loaded. Please load a spreadsheet first."

        try:
            df = spreadsheet_state.df

            # Generate summary statistics
            summary = f"Data Summary:\n"
            summary += f"- Total rows: {len(df)}\n"
            summary += f"- Columns: {', '.join(df.columns.tolist())}\n\n"

            # Add descriptive statistics for numeric columns
            numeric_cols = df.select_dtypes(include=['int64', 'float64']).columns
            if len(numeric_cols) > 0:
                summary += "Numeric Statistics:\n"
                for col in numeric_cols:
                    summary += f"- {col}: mean={df[col].mean():.2f}, min={df[col].min():.2f}, max={df[col].max():.2f}\n"
                summary += "\n"

            # Show sample data
            if "top" in instruction.lower():
                import re
                match = re.search(r'top (\d+)', instruction.lower())
                n = int(match.group(1)) if match else 5
                summary += f"Top {n} rows:\n"
                summary += df.head(n).to_string(index=False)
            else:
                summary += "Sample data (first 5 rows):\n"
                summary += df.head(5).to_string(index=False)

            spreadsheet_state.history.append(f"Generated summary: {instruction}")

            return summary

        except Exception as e:
            return f"Error generating summary: {str(e)}"

    async def _arun(self, instruction: str) -> str:
        """Async version."""
        return self._run(instruction)


class LoadSpreadsheetInput(BaseModel):
    """Input schema for LoadSpreadsheet tool."""
    file_path: str = Field(description="Path to the spreadsheet file (CSV, XLSX, or XLS)")


class LoadSpreadsheetTool(BaseTool):
    """Tool for loading a spreadsheet file."""

    name: str = "load_spreadsheet"
    description: str = """
    Load a spreadsheet file (CSV, Excel) into memory.
    This must be done before any query, processing, or summarization operations.

    Input: file path to the spreadsheet
    Supported formats: .csv, .xlsx, .xls
    """
    args_schema: type[BaseModel] = LoadSpreadsheetInput

    def _run(self, file_path: str) -> str:
        """Load the spreadsheet."""
        try:
            result = spreadsheet_state.load_spreadsheet(file_path)
            info = spreadsheet_state.get_info()
            return f"{result}\n\n{info}"
        except Exception as e:
            return f"Error loading spreadsheet: {str(e)}"

    async def _arun(self, file_path: str) -> str:
        """Async version."""
        return self._run(file_path)


class GetSpreadsheetInfoTool(BaseTool):
    """Tool for getting current spreadsheet information."""

    name: str = "get_spreadsheet_info"
    description: str = """
    Get information about the currently loaded spreadsheet.
    Shows number of rows, columns, column names, and memory usage.
    """

    def _run(self) -> str:
        """Get spreadsheet info."""
        return spreadsheet_state.get_info()

    async def _arun(self) -> str:
        """Async version."""
        return self._run()


def get_tools():
    """Return list of all tools."""
    return [
        LoadSpreadsheetTool(),
        GetSpreadsheetInfoTool(),
        QuerySpreadsheetTool(),
        ProcessSpreadsheetTool(),
        SummarizeResultsTool(),
    ]
