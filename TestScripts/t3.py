import pandas as pd

def compare_dataframes(df1: pd.DataFrame, df2: pd.DataFrame, left_keys: list, right_keys: list):
    # Merge using multiple keys
    merged = df1.merge(
        df2,
        left_on=left_keys,
        right_on=right_keys,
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

    # Columns to compare (exclude key columns)
    value_cols_df1 = [c for c in df1.columns if c not in left_keys]
    value_cols_df2 = [c for c in df2.columns if c not in right_keys]

    mismatched = both[
        (both[[c + "_df1" for c in value_cols_df1]].values !=
         both[[c + "_df2" for c in value_cols_df2]].values).any(axis=1)
    ]

    return left_only, right_only, mismatched


df1 = pd.DataFrame({
    "emp_id": [1, 1, 2],
    "dept_id": [10, 20, 10],
    "salary": [1000, 2000, 3000]
})

df2 = pd.DataFrame({
    "id": [1, 2, 1],
    "dept": [10, 10, 30],
    "salary": [1000, 3500, 2000]
})

left_only, right_only, mismatched = compare_dataframes(
    df1, df2,
    left_keys=["emp_id", "dept_id"],
    right_keys=["id", "dept"]
)

print("🔹 Left Only:\n", left_only)
print("\n🔹 Right Only:\n", right_only)
print("\n🔹 Mismatched:\n", mismatched)

