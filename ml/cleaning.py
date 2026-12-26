import pandas as pd

from ml import config


def report(df, rule):
    """Print how many rows are left after a rule."""
    print(f"{rule:<30} {len(df):>7} rows")


def clean_used(df):
    report(df, "Start")

    df = df.drop_duplicates()
    report(df, "Remove exact duplicates")

    # Keep only our columns and rename them
    df = df[list(config.USED_COLUMNS)].rename(columns=config.USED_COLUMNS)

    for column in ["body_type", "fuel_type", "transmission", "owner_type", "city"]:
        df[column] = df[column].str.strip().str.lower()

    df = df[df["price"] > 0]
    report(df, "Drop missing or zero price")

    df = df[df["km"] < config.MAX_KM]
    report(df, "Drop very high km")

    df = df[df["year"] >= config.MIN_YEAR]
    report(df, "Drop old years")

    df = df[df["price"] <= config.MAX_USED_PRICE]
    report(df, "Drop impossible prices")

    reference_year = df["year"].max()
    df = df.assign(vehicle_age=reference_year - df["year"])
    print("Reference year:", reference_year)

    return df

def clean_new(df):
    report(df, "Start")

    # Ignore the first column (row number) when looking for duplicates
    df = df[~df.iloc[:, 1:].duplicated()].copy()
    report(df, "Remove duplicates")

    # Recover missing makes from the model name
    for brand in ["Mercedes-Benz", "Rolls-Royce"]:
        match = df["Make"].isna() & df["Model"].str.startswith(brand, na=False)
        df.loc[match, "Make"] = brand
    df.loc[df["Make"].isna() & (df["Model"] == "Go+"), "Make"] = "Datsun"

    # Keep only our columns and rename them
    df = df[list(config.NEW_COLUMNS)].rename(columns=config.NEW_COLUMNS)

    for column in ["make", "body_type", "fuel_type"]:
        df[column] = df[column].str.strip().str.lower()

    df["make"] = df["make"].replace({
        "maruti suzuki r": "maruti suzuki",
        "land rover rover": "land rover",
    })
    df["body_type"] = df["body_type"].str.split(",").str[0].str.strip()

    df = df[df["fuel_type"] != "electric"].copy()
    report(df, "Drop electric cars")

    # Turn text into numbers
    price = df["price"].str.replace("Rs.", "", regex=False)
    price = price.str.replace(",", "", regex=False).str.strip()
    df["price"] = pd.to_numeric(price, errors="coerce")

    size = df["displacement"].str.replace("cc", "", regex=False).str.strip()
    df["displacement"] = pd.to_numeric(size, errors="coerce")

    df = df[df["price"] > 0]
    report(df, "Drop missing or zero price")

    print("Makes still missing:", df["make"].isna().sum())

    return df

if __name__ == "__main__":
    raw = pd.read_csv(config.USED_FILE, low_memory=False)
    used = clean_used(raw)

    print()
    print(used.head().to_string())
    print()
    print(used[["year", "km", "price", "vehicle_age"]].describe().round(0).to_string())

    print("\n--- New cars ---")
    new = clean_new(pd.read_csv(config.NEW_FILE, low_memory=False))
    print(new.head().to_string())
    print(new[["price", "displacement", "seats"]].describe().round(0).to_string())
    print(new["make"].value_counts().to_string())