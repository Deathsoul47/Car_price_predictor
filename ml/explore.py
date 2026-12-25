import pandas as pd

df = pd.read_csv("data/cars_data_clean.csv", low_memory=False)

numbers = ["myear", "km", "listed_price"]
texts = ["body", "fuel", "transmission", "owner_type", "City"]
used = df[numbers + texts]

print("Size:", df.shape)

print("\nFirst 5 rows:")
print(used.head().to_string())

print("\nMissing values:")
print(used.isna().sum())

print("\nExact duplicate rows:", df.duplicated().sum())

print("\nNumber summary:")
print(used[numbers].describe().round(0).to_string())

for column in texts:
    print(f"\n--- {column}: {used[column].nunique()} different values ---")
    print(used[column].value_counts(dropna=False).head(20))

columns = ["oem", "model", "myear", "km", "listed_price"]
by_price = df.sort_values("listed_price")

print("\n10 cheapest cars:")
print(by_price[columns].head(10).to_string(index=False))

print("\n10 most expensive cars:")
print(by_price[columns].tail(10).to_string(index=False))
