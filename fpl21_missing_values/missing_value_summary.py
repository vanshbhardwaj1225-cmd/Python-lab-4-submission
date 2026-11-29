import pandas as pd

n = int(input().strip())
rows = []
for _ in range(n):
    parts = input().split()
    category = parts[0]
    val_text = parts[1] if len(parts) > 1 else "NA"
    rows.append({"category": category, "value": val_text})

df = pd.DataFrame(rows)
df["value"] = pd.to_numeric(df["value"], errors="coerce")

missing_count = int(df["value"].isna().sum())
df["value"] = df["value"].fillna(df.groupby("category")["value"].transform("mean"))

print(f"Missing Values Filled: {missing_count}")

group_means = df.groupby("category")["value"].mean().sort_index()
for cat, avg_val in group_means.items():
    print(f"{cat}: {avg_val:.2f}")

df.to_csv("cleaned_data.csv", index=False)