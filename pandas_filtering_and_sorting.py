import pandas as pd


def load_sample_data() -> pd.DataFrame:
    """Creates and returns a sample DataFrame of employee performance and sales data."""
    data = {
        "Employee_ID": [101, 102, 103, 104, 105, 106, 107, 108],
        "Name": ["Aarav", "Priya", "Rohan", "Sneha", "Vikram", "Ananya", "Kabir", "Meera"],
        "Department": ["Sales", "Engineering", "Sales", "Marketing", "Engineering", "Marketing", "Sales", "HR"],
        "Region": ["North", "West", "South", "North", "East", "West", "East", "South"],
        "Salary": [65000, 95000, 72000, 68000, 105000, 74000, 61000, 58000],
        "Performance_Score": [4.2, 4.8, 3.9, 4.5, 4.9, 4.1, 3.5, 4.4],
        "Experience_Years": [3, 6, 4, 3, 8, 5, 2, 4],
    }
    return pd.DataFrame(data)


def demonstrate_filtering_and_sorting(df: pd.DataFrame) -> None:
    """Demonstrates various Pandas filtering and sorting techniques."""
    print("=" * 60)
    print("FPL20: PANDAS FILTERING AND SORTING")
    print("=" * 60)

    # 1. Original Dataset
    print("\n--- 1. Original Dataset ---")
    print(df.to_string(index=False))

    # 2. Single Condition Filtering
    print("\n--- 2. Filter: High Performers (Performance_Score >= 4.5) ---")
    high_performers = df[df["Performance_Score"] >= 4.5]
    print(high_performers.to_string(index=False))

    # 3. Multiple Condition Filtering (AND / OR)
    print("\n--- 3. Filter: Sales Dept with Salary > 62,000 ---")
    sales_filtered = df[(df["Department"] == "Sales") & (df["Salary"] > 62000)]
    print(sales_filtered.to_string(index=False))

    # 4. Membership Filtering using .isin()
    print("\n--- 4. Filter: Employees in North or West Regions ---")
    region_filtered = df[df["Region"].isin(["North", "West"])]
    print(region_filtered.to_string(index=False))

    # 5. Query Method Filtering
    print("\n--- 5. Filter using .query(): Engineering with > 5 Years Exp ---")
    query_filtered = df.query("Department == 'Engineering' and Experience_Years > 5")
    print(query_filtered.to_string(index=False))

    # 6. Single Column Sorting (Descending)
    print("\n--- 6. Sort: By Salary (Highest to Lowest) ---")
    sorted_by_salary = df.sort_values(by="Salary", ascending=False)
    print(sorted_by_salary.to_string(index=False))

    # 7. Multi-Column Sorting
    print("\n--- 7. Sort: By Department (A-Z), then Performance Score (High-Low) ---")
    multi_sorted = df.sort_values(
        by=["Department", "Performance_Score"], ascending=[True, False]
    )
    print(multi_sorted.to_string(index=False))

    # 8. Combined Filtering, Sorting, and Column Selection
    print("\n--- 8. Top 3 Experienced Employees (Score > 4.0) ---")
    top_experienced = (
        df[df["Performance_Score"] > 4.0]
        .sort_values(by="Experience_Years", ascending=False)
        .loc[:, ["Name", "Department", "Experience_Years", "Performance_Score"]]
        .head(3)
    )
    print(top_experienced.to_string(index=False))
    print("=" * 60)


def main():
    df = load_sample_data()
    demonstrate_filtering_and_sorting(df)


if __name__ == "__main__":
    main()