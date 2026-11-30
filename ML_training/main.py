from pathlib import Path


# import joblib
import numpy as np
import pandas as pd
import skops.io as sio

from sklearn.compose import ColumnTransformer
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import GridSearchCV, KFold, cross_val_predict
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import Binarizer, KBinsDiscretizer, OneHotEncoder
from xgboost import XGBRegressor

DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "bedtime_screentime_sleep_debt.csv"

MODEL_DIR = Path(__file__).resolve().parents[1] / "ML_training" / "artifacts"
MODEL_DIR.mkdir(parents=True, exist_ok=True)

TARGET = "next_day_fatigue_score"
FEATURES = [
    "bedtime_phone_minutes",
    "blue_light_filter_active",
    "caffeine_post_5pm_mg",
    "physical_activity_min",
    "primary_bedtime_app",
    "chronotype",
]

PHONE_COL = "bedtime_phone_minutes"
BLUE_LIGHT_COL = "blue_light_filter_active"
CAFFEINE_COL = "caffeine_post_5pm_mg"
ACTIVITY_COL = "physical_activity_min"
APP_COL = "primary_bedtime_app"
CHRONOTYPE_COL = "chronotype"


def load_data(path=DATA_PATH):
    df = pd.read_csv(path)
    X = df[FEATURES].copy()
    y = df[TARGET]
    return X, y


def build_preprocessor(features):
    transformers = []

    if PHONE_COL in features:
        transformers.append(
            ("phone_bins", KBinsDiscretizer(n_bins=10, encode="ordinal", strategy="quantile"), [PHONE_COL])
        )
    if BLUE_LIGHT_COL in features:
        transformers.append(("blue_light", "passthrough", [BLUE_LIGHT_COL]))
    if CAFFEINE_COL in features:
        transformers.append(("caffeine", Binarizer(threshold=0), [CAFFEINE_COL]))
    if ACTIVITY_COL in features:
        transformers.append(
            ("activity_bins", KBinsDiscretizer(n_bins=5, encode="ordinal", strategy="quantile"), [ACTIVITY_COL])
        )

    categorical = [c for c in (APP_COL, CHRONOTYPE_COL) if c in features]
    if categorical:
        transformers.append(
            ("onehot", OneHotEncoder(handle_unknown="ignore", sparse_output=False), categorical)
        )

    return ColumnTransformer(transformers=transformers, remainder="drop")


def build_pipeline(features=FEATURES):
    return Pipeline(
        steps=[
            ("preprocess", build_preprocessor(features)),
            ("model", XGBRegressor(objective="reg:squarederror", random_state=42, n_jobs=-1)),
        ]
    )


def train_best(X, y, params):

    cv = KFold(n_splits=6, shuffle=True, random_state=42)
    search = GridSearchCV(
        build_pipeline(),
        params,
        cv=cv,
        scoring="neg_root_mean_squared_error",
        n_jobs=-1,
        verbose=2,
    )
    search.fit(X, y)

    print(f"Best CV RMSE: {-search.best_score_:.4f}")
    return search.best_estimator_, search.best_params_


def main():
    X, y = load_data()

    PARAM_GRID = {
        "model__n_estimators": [80, 100, 200, 400],
        "model__max_depth": [2, 3, 4],
        "model__learning_rate": [0.01, 0.05, 0.1, 0.2, 0.3, 0.4],
        "model__subsample": [0.8, 1.0],
        "model__colsample_bytree": [0.8, 1.0],
    }

    model, best_params = train_best(X, y, PARAM_GRID)

    sio.dump(model, MODEL_DIR / "sleep_fatigue_pipeline.skops")
    # joblib.dump(model, MODEL_DIR / "sleep_fatigue_pipeline.joblib")

    print("\n=== Best params ===")
    for key, value in best_params.items():
        print(f"{key}: {value}")


    cv = KFold(n_splits=10, shuffle=True, random_state=10)
    preds = cross_val_predict(model, X, y, cv=cv, n_jobs=-1)

    rmse = np.sqrt(mean_squared_error(y, preds))
    mae = mean_absolute_error(y, preds)
    r2 = r2_score(y, preds)
    mape = np.mean(np.abs((y - preds) / y)) * 100

    print("\n=== Cross-validated metrics ===")
    print(f"RMSE: {rmse:.4f}")
    print(f"MAE:  {mae:.4f}")
    print(f"R2:   {r2:.4f}")
    print(f"MAPE: {mape:.2f}%")


if __name__ == "__main__":
    main()
