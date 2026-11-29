import pandas as pd

n = int(input("Enter number of records: "))

category = []
value = []

i = 0

while i < n:
    c, v = input("Enter category and value: ").split()
    category.append(c)
    value.append(v)
    i += 1

df = pd.DataFrame({
    "category": category,
    "value": value
})

df["value"] = pd.to_numeric(df["value"], errors="coerce")

count = df["value"].isnull().sum()

# Fill missing values
for c in df["category"].unique():
    m = df.loc[df["category"] == c, "value"].mean()
    df.loc[
        (df["category"] == c) & df["value"].isnull(),
        "value"
    ] = m

print("Missing values filled:", count)

print("Category averages:")

result = df.groupby("category")["value"].mean().sort_index()

for c, v in result.items():
    print(c, ":", round(v, 2))

df.to_csv("cleaned_data.csv", index=False)

print("File saved successfully")