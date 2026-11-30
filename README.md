# FPL20: Pandas Filtering and Sorting

A practical Python guide and utility demonstrating essential data manipulation techniques using the **Pandas** library. This script showcases how to subset, query, and organize tabular datasets cleanly and efficiently.

## Features

- **Single & Multi-Condition Filtering:** Subset rows using boolean indexing with logical operators (`&`, `|`).
- **Membership Filtering:** Filter categorical columns cleanly using `.isin()`.
- **Expression-Based Queries:** Use readable SQL-like strings via `.query()`.
- **Single & Multi-Column Sorting:** Order records by one or multiple columns with custom ascending/descending rules using `.sort_values()`.
- **Method Chaining:** Combine filtering, sorting, column projection (`.loc`), and slicing (`.head()`) into clean data pipelines.

## Prerequisites

- Python 3.7 or higher
- Pandas

## Installation

1. Clone or download the project files.
2. Install Pandas via `pip`:
   ```bash
   pip install pandas
   ```

## Usage

Run the Python script directly from the terminal to view each filtering and sorting operation in action:

```bash
python pandas_filtering_sorting.py
```

## Example Operations Included

1. **Threshold Filtering:** `df[df["Performance_Score"] >= 4.5]`
2. **Compound Boolean Logic:** `df[(df["Department"] == "Sales") & (df["Salary"] > 62000)]`
3. **List Membership:** `df[df["Region"].isin(["North", "West"])]`
4. **Query Syntax:** `df.query("Department == 'Engineering' and Experience_Years > 5")`
5. **Multi-Level Sorting:** `df.sort_values(by=["Department", "Performance_Score"], ascending=[True, False])`
