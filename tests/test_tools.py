"""
Unit tests for spreadsheet tools.
"""

import unittest
import pandas as pd
import os
import sys

# Add parent directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from tools import (
    LoadSpreadsheetTool,
    QuerySpreadsheetTool,
    ProcessSpreadsheetTool,
    SummarizeResultsTool,
    GetSpreadsheetInfoTool,
    spreadsheet_state
)


class TestSpreadsheetTools(unittest.TestCase):
    """Test cases for spreadsheet tools."""

    @classmethod
    def setUpClass(cls):
        """Create a test CSV file."""
        cls.test_file = 'tests/test_data.csv'
        test_data = {
            'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eve'],
            'Age': [25, 30, 35, 40, 45],
            'Sales': [1000, 1500, 2000, 2500, 3000],
            'Revenue': [10000, 15000, 20000, 25000, 30000],
            'Cost': [7000, 10000, 13000, 16000, 19000]
        }
        df = pd.DataFrame(test_data)
        os.makedirs('tests', exist_ok=True)
        df.to_csv(cls.test_file, index=False)

    @classmethod
    def tearDownClass(cls):
        """Clean up test file."""
        if os.path.exists(cls.test_file):
            os.remove(cls.test_file)

    def setUp(self):
        """Reset state before each test."""
        spreadsheet_state.df = None
        spreadsheet_state.original_df = None
        spreadsheet_state.history = []

    def test_load_spreadsheet(self):
        """Test loading a spreadsheet."""
        tool = LoadSpreadsheetTool()
        result = tool._run(self.test_file)

        self.assertIn("Loaded 5 rows", result)
        self.assertIn("5 columns", result)
        self.assertIsNotNone(spreadsheet_state.df)

    def test_query_filter(self):
        """Test filtering data."""
        # Load data first
        load_tool = LoadSpreadsheetTool()
        load_tool._run(self.test_file)

        # Query
        query_tool = QuerySpreadsheetTool()
        result = query_tool._run("where Sales > 2000")

        self.assertIn("2 rows", result)  # Should return 2 rows (David and Eve)

    def test_query_column_selection(self):
        """Test selecting specific columns."""
        # Load data first
        load_tool = LoadSpreadsheetTool()
        load_tool._run(self.test_file)

        # Query
        query_tool = QuerySpreadsheetTool()
        result = query_tool._run("select columns: Name, Sales")

        self.assertIn("Name", result)
        self.assertIn("Sales", result)

    def test_process_add_column(self):
        """Test adding a calculated column."""
        # Load data first
        load_tool = LoadSpreadsheetTool()
        load_tool._run(self.test_file)

        # Process
        process_tool = ProcessSpreadsheetTool()
        result = process_tool._run("add a Profit column as Revenue - Cost")

        self.assertIn("Successfully added column 'Profit'", result)
        self.assertIn("Profit", spreadsheet_state.df.columns)

    def test_process_groupby(self):
        """Test groupby operation."""
        # Load data first
        load_tool = LoadSpreadsheetTool()
        load_tool._run(self.test_file)

        # Add a category column for grouping
        spreadsheet_state.df['Category'] = ['A', 'A', 'B', 'B', 'B']

        # Process
        process_tool = ProcessSpreadsheetTool()
        result = process_tool._run("group by Category and sum Sales")

        self.assertIn("Grouped by", result)

    def test_summarize_results(self):
        """Test summarization."""
        # Load data first
        load_tool = LoadSpreadsheetTool()
        load_tool._run(self.test_file)

        # Summarize
        summarize_tool = SummarizeResultsTool()
        result = summarize_tool._run("summarize the data")

        self.assertIn("Data Summary", result)
        self.assertIn("5", result)  # Should mention 5 rows

    def test_get_info(self):
        """Test getting spreadsheet info."""
        # Load data first
        load_tool = LoadSpreadsheetTool()
        load_tool._run(self.test_file)

        # Get info
        info_tool = GetSpreadsheetInfoTool()
        result = info_tool._run()

        self.assertIn("Current Spreadsheet Info", result)
        self.assertIn("Rows: 5", result)
        self.assertIn("Columns: 5", result)

    def test_reset_functionality(self):
        """Test resetting to original state."""
        # Load data
        load_tool = LoadSpreadsheetTool()
        load_tool._run(self.test_file)

        original_shape = spreadsheet_state.df.shape

        # Add column
        process_tool = ProcessSpreadsheetTool()
        process_tool._run("add a Profit column as Revenue - Cost")

        # Check column was added
        self.assertIn("Profit", spreadsheet_state.df.columns)

        # Reset
        result = spreadsheet_state.reset()

        # Check reset worked
        self.assertEqual(spreadsheet_state.df.shape, original_shape)
        self.assertNotIn("Profit", spreadsheet_state.df.columns)

    def test_error_no_spreadsheet_loaded(self):
        """Test error when no spreadsheet is loaded."""
        query_tool = QuerySpreadsheetTool()
        result = query_tool._run("show all rows")

        self.assertIn("No spreadsheet loaded", result)


class TestSpreadsheetState(unittest.TestCase):
    """Test cases for SpreadsheetState class."""

    def setUp(self):
        """Reset state before each test."""
        spreadsheet_state.df = None
        spreadsheet_state.original_df = None
        spreadsheet_state.history = []

    def test_initial_state(self):
        """Test initial state."""
        info = spreadsheet_state.get_info()
        self.assertIn("No spreadsheet loaded", info)

    def test_history_tracking(self):
        """Test operation history tracking."""
        # Create test file
        test_file = 'tests/temp_test.csv'
        df = pd.DataFrame({'A': [1, 2, 3]})
        os.makedirs('tests', exist_ok=True)
        df.to_csv(test_file, index=False)

        try:
            # Load
            spreadsheet_state.load_spreadsheet(test_file)
            self.assertEqual(len(spreadsheet_state.history), 1)
            self.assertIn("Loaded spreadsheet", spreadsheet_state.history[0])

            # Reset
            spreadsheet_state.reset()
            self.assertEqual(len(spreadsheet_state.history), 2)
            self.assertIn("Reset", spreadsheet_state.history[1])
        finally:
            if os.path.exists(test_file):
                os.remove(test_file)


if __name__ == '__main__':
    unittest.main()
