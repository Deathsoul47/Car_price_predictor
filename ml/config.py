# Settings only: no data processing in this file

# Where the raw files are
USED_FILE = "data/cars_data_clean.csv"
NEW_FILE = "data/cars_ds_final.csv"
MODELS_DIR = "models"

# Source column name -> project name
USED_COLUMNS = {
    "oem": "make",
    "model": "model",
    "myear": "year",
    "km": "km",
    "body": "body_type",
    "fuel": "fuel_type",
    "transmission": "transmission",
    "owner_type": "owner_type",
    "City": "city",
    "listed_price": "price",
}

NEW_COLUMNS = {
    "Make": "make",
    "Body_Type": "body_type",
    "Fuel_Type": "fuel_type",
    "Displacement": "displacement",
    "Seating_Capacity": "seats",
    "Ex-Showroom_Price": "price",
}

# Cleaning rules
MIN_YEAR = 1990
MAX_KM = 1_000_000               # drop this much or more
MAX_USED_PRICE = 100_000_000     # 10 crore; drop anything above
MIN_CATEGORY_ROWS = 10           # smaller groups become "rare"

# Training
USED_NUMBERS = ["vehicle_age", "km"]
USED_TEXTS = [
    "make", "model", "body_type", "fuel_type", "transmission", "owner_type", "city"
]
NEW_NUMBERS = ["displacement", "seats"]
NEW_TEXTS = ["make", "body_type", "fuel_type"]
SEED = 42
TEST_SIZE = 0.2
