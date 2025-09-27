import pandas as pd

def compare_dataframes(df1: pd.DataFrame, df2: pd.DataFrame, left_key: str, right_key: str):
    # Merge with different keys
    merged = df1.merge(
        df2,
        left_on=left_key,
        right_on=right_key,
        how="outer",
        suffixes=("_df1", "_df2"),
        indicator=True
    )

    # Left-only rows
    left_only = merged[merged["_merge"] == "left_only"]

    # Right-only rows
    right_only = merged[merged["_merge"] == "right_only"]

    # Rows where keys match but other values differ
    both = merged[merged["_merge"] == "both"]

    # Value columns to compare (drop keys)
    value_cols_df1 = [c for c in df1.columns if c != left_key]
    value_cols_df2 = [c for c in df2.columns if c != right_key]

    mismatched = both[
        (both[[c + "_df1" for c in value_cols_df1]].values !=
         both[[c + "_df2" for c in value_cols_df2]].values).any(axis=1)
    ]

    return left_only, right_only, mismatched

df1 = pd.DataFrame({
    "emp_id": [1, 2, 3],
    "age": [10, 20, 30],
    "city": ["Bangalore", "Chennai", "Hyderabad"]
})

df2 = pd.DataFrame({
    "id": [1, 3, 4],
    "age": [10, 35, 40],
    "city": ["Bangalore", "Hyderabad1", "Pune"]
})

left_only, right_only, mismatched = compare_dataframes(df1, df2, left_key="emp_id", right_key="id")

print("🔹 Left Only:\n", left_only)
print("\n🔹 Right Only:\n", right_only)
print("\n🔹 Mismatched:\n", mismatched)
