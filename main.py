import pandas as pd

data = {
    "name": ["Alice", "Bob", "Charlie"],
    "age": [25, 30, 35]
}

df = pd.DataFrame(data)
df_filtered = df[df["age"] > 28]

df_filtered.to_csv("output.csv", index=False)

print("Local pipeline executed!")