import json
from datetime import date

import joblib
import numpy as np
import pandas as pd
from sklearn.dummy import DummyRegressor
from sklearn.ensemble import HistGradientBoostingRegressor, RandomForestRegressor
from sklearn.linear_model import Ridge
from sklearn.metrics import mean_absolute_error, r2_score, root_mean_squared_error
from sklearn.model_selection import cross_val_score, train_test_split

from ml import config
from ml.cleaning import clean_new, clean_used
from ml.pipeline import build_pipeline


def train_and_save(kind, data, numbers, texts, extra_info):
    print(f"\n========== {kind.upper()} CARS ==========")
    X = data[numbers + texts]
    y = data["price"]
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=config.TEST_SIZE, random_state=config.SEED
    )

    models = {
        "Median guess": DummyRegressor(strategy="median"),
        "Ridge": Ridge(),
        "Random Forest": RandomForestRegressor(
            n_estimators=100, random_state=config.SEED, n_jobs=-1
        ),
        "Hist Gradient Boosting": HistGradientBoostingRegressor(
            random_state=config.SEED
        ),
    }

    results = {}
    for name, model in models.items():
        scores = cross_val_score(
            build_pipeline(numbers, texts, model), X_train, y_train,
            cv=5, scoring="neg_mean_absolute_error",
        )
        results[name] = -scores.mean()
        print(f"{name:<25} MAE: Rs. {results[name]:>10,.0f}")

    winner = min(results, key=results.get)
    best = build_pipeline(numbers, texts, models[winner])
    best.fit(X_train, y_train)
    predicted = best.predict(X_test)

    mae = mean_absolute_error(y_test, predicted)
    rmse = root_mean_squared_error(y_test, predicted)
    r2 = r2_score(y_test, predicted)
    print("Winner:", winner)
    print(f"Test MAE: Rs. {mae:,.0f} | RMSE: Rs. {rmse:,.0f} | R2: {r2:.3f}")

    table = X_test.assign(actual=y_test, predicted=predicted.round())
    table["error"] = (table["actual"] - table["predicted"]).abs()
    print("\nTen worst predictions:")
    print(table.sort_values("error", ascending=False).head(10).to_string(index=False))

    info = {
        "version": f"{kind}-v1",
        "training_date": date.today().isoformat(),
        "model": winner,
        "rows": len(data),
        "mae": mae,
        "rmse": rmse,
        "r2": r2,
        "allowed_values": {
            column: sorted(X_train[column].dropna().unique().tolist())
            for column in texts
        },
        **extra_info,
    }

    model_path = f"{config.MODELS_DIR}/{kind}_model.joblib"
    joblib.dump(best, model_path, compress=3)
    with open(f"{config.MODELS_DIR}/{kind}_info.json", "w") as file:
        json.dump(info, file, indent=2)

    loaded = joblib.load(model_path)
    same = np.allclose(loaded.predict(X_test.head()), best.predict(X_test.head()))
    print("Saved. Reload check passed:", same)


def main():
    used = clean_used(pd.read_csv(config.USED_FILE, low_memory=False))
    train_and_save("used", used, config.USED_NUMBERS, config.USED_TEXTS, {
        "dataset": "sukritchatterjee/used-cars-dataset-cardekho",
        "reference_year": int(used["year"].max()),
        "data_range": f"model years {used['year'].min()}-{used['year'].max()}",
    })

    new = clean_new(pd.read_csv(config.NEW_FILE, low_memory=False))
    train_and_save("new", new, config.NEW_NUMBERS, config.NEW_TEXTS, {
        "dataset": "shreyrmishra/car-dataset",
        "reference_year": None,
        "data_range": "not recorded in the dataset",
    })


if __name__ == "__main__":
    main()
