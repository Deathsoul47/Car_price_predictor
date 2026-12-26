import numpy as np
from sklearn.compose import ColumnTransformer, TransformedTargetRegressor
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from ml import config


def build_pipeline(numbers, texts, model):
    number_steps = Pipeline([
        ("fill", SimpleImputer(strategy="median")),
        ("scale", StandardScaler()),
    ])

    text_steps = Pipeline([
        ("fill", SimpleImputer(strategy="most_frequent")),
        ("encode", OneHotEncoder(
            min_frequency=config.MIN_CATEGORY_ROWS,
            handle_unknown="ignore",
            sparse_output=False,
        )),
    ])

    prepare = ColumnTransformer([
        ("numbers", number_steps, numbers),
        ("texts", text_steps, texts),
    ])

    full = Pipeline([("prepare", prepare), ("model", model)])

    # Learn log(price), then convert predictions back to rupees
    return TransformedTargetRegressor(
        regressor=full, func=np.log, inverse_func=np.exp
    )

