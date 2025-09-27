import pandas as pd

def compare_dataframes(df1: pd.DataFrame, df2: pd.DataFrame, key_cols):

    # Outer join with indicator
    merged = df1.merge(
        df2, on=key_cols, how="outer", suffixes=("_df1", "_df2"), indicator=True
    )

    # Left-only rows
    left_only = merged[merged["_merge"] == "left_only"]

    # Right-only rows
    right_only = merged[merged["_merge"] == "right_only"]

    # Rows where keys match but other values differ
    both = merged[merged["_merge"] == "both"]
    value_cols = [c for c in df1.columns if c not in key_cols]
    mismatched = both[
        (both[[c + "_df1" for c in value_cols]].values !=
         both[[c + "_df2" for c in value_cols]].values).any(axis=1)
    ]

    return left_only, right_only, mismatched

# 🔹 Example usage
df1 = pd.DataFrame({
    "id": [1, 2, 3], "age": [10, 20, 30], "city": ["Bangalore", "Chennai", "Hyderabad"]
})

df2 = pd.DataFrame({
    "id": [1, 3, 4],  "age": [10, 35, 40],  "city": ["Bangalore", "Hyderabad1", "Pune"]
})

left_only, right_only, mismatched = compare_dataframes(df1, df2, key_cols=["id"])

print("🔹 Left Only:\n", left_only)
print("\n🔹 Right Only:\n", right_only)
print("\n🔹 Mismatched:\n", mismatched)

left_only.to_csv("left_only.csv", index=False)


