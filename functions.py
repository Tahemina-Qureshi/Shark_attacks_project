# Define function for inspection of columns
from IPython.display import display
import pandas as pd


def inspect_column(df, col, top=10):
    """Quick inspection of one column."""
    print(f"=== {col} ===")
    print("Unique values:")
    print(df[col].unique())

    print("\nNumber of unique values:")
    print(df[col].nunique())

    print("\nValue counts (including missing):")
    display(df[col].value_counts(dropna=False).head(top))

    print("\nData type:")
    display(df[col].dtype)

    print("\nMissing values:")
    display(df[col].isna().sum())

    print(f"Percentage of missing values: {df[col].isna().mean() * 100:.1f}%")


def percent_counts(df, col, exclude=None, decimals=1):
    """Counts and percentages for one column, and the n they are based on."""
    data = df[col]

    # 1. Remove the values we do not want to count (a single value or a list)
    if exclude is None:
        exclude = []
    elif isinstance(exclude, str):
        exclude = [exclude]
    n_excluded = data.isin(exclude).sum()
    n_missing = data.isna().sum()
    data = data[~data.isin(exclude)].dropna()

    # 2. Counts of each value
    counts = data.value_counts()

    # 3. Percentages, out of the rows that are left
    percents = (counts / counts.sum() * 100).round(decimals)

    # 4. Combine into one table, print the n, and return the table
    table = pd.concat([counts, percents], axis=1)
    table.columns = ["count", "percent"]
    print(f"Counts and percentages for {col} column")
    print(f"n = {len(data):,} (excluded {n_excluded:,}, missing {n_missing:,})")
    return table


def pivot_analysis(df, index, columns=None):
    """Count rows for each combination of `index` (and optionally `columns`)."""
    return df.pivot_table(
        index=index,
        columns=columns,
        aggfunc="size",
        fill_value=0,
    )