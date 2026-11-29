import pandas as pd

n = int(input().strip())
rows = []
for _ in range(n):
    name, marks, attendance = input().split()
    rows.append({
        "name": name,
        "marks": int(marks),
        "attendance": int(attendance),
    })

df = pd.DataFrame(rows)
eligible = df[(df["marks"] >= 60) & (df["attendance"] >= 75)].copy()

if eligible.empty:
    print("No Eligible Students")
else:
    eligible = eligible.sort_values(by=["marks", "name"], ascending=[False, True])
    for _, row in eligible.iterrows():
        print(f"{row['name']} {row['marks']} {row['attendance']}")
    print(f"Total Eligible: {len(eligible)}")