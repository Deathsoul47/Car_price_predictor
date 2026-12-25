import pandas as pd

df = pd.read_csv("data/cars_ds_final.csv", low_memory=False)

columns = ["Make", "Body_Type", "Fuel_Type", "Displacement",
           "Seating_Capacity", "Ex-Showroom_Price"]
new = df[columns]

print("Size:", df.shape)

print("\nFirst 5 rows:")
print(new.head().to_string())

print("\nData types:")
print(new.dtypes)

print("\nMissing values:")
print(new.isna().sum())

print("\nExact duplicate rows:", df.duplicated().sum())

# The first column is only a row number, so also check without it
print("Duplicates ignoring first column:", df.iloc[:, 1:].duplicated().sum())

for column in ["Make", "Body_Type", "Fuel_Type"]:
    print(f"\n--- {column}: {new[column].nunique()} different values ---")
    print(new[column].value_counts(dropna=False).to_string())