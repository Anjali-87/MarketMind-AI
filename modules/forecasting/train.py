
import pandas as pd
import joblib

from pathlib import Path
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error


# ==========================================
# PROJECT PATHS
# ==========================================

PROJECT_ROOT = Path(__file__).resolve().parents[2]

MODEL_DIR = PROJECT_ROOT / "models"
MODEL_DIR.mkdir(parents=True, exist_ok=True)

MODEL_PATH = MODEL_DIR / "demand_forecasting_model.pkl"


# ==========================================
# LOAD DATASET
# ==========================================

def load_training_data():

    from modules.forecasting.data_preprocessing import prepare_data

    return prepare_data()


# ==========================================
# ADVANCED FEATURE ENGINEERING
# ==========================================

def create_features(df):

    df = df.copy()

    df = df.sort_values(
        ["product_id", "date"]
    ).reset_index(drop=True)

    # Product and event mappings
    product_categories = sorted(
        df["product_id"].unique()
    )

    event_categories = sorted(
        df["seasonal_event"]
        .fillna("None")
        .astype(str)
        .unique()
    )

    product_mapping = {
        value: index
        for index, value in enumerate(product_categories)
    }

    event_mapping = {
        value: index
        for index, value in enumerate(event_categories)
    }

    df["product_code"] = df["product_id"].map(
        product_mapping
    )

    df["event_code"] = (
        df["seasonal_event"]
        .fillna("None")
        .astype(str)
        .map(event_mapping)
    )

    # --------------------------------------
    # 1. CALENDAR FEATURES
    # --------------------------------------

    df["day"] = df["date"].dt.day

    df["month"] = df["date"].dt.month

    df["day_of_week"] = df["date"].dt.day_of_week

    df["day_of_year"] = df["date"].dt.day_of_year

    df["is_weekend"] = (
        df["day_of_week"] >= 5
    ).astype(int)

    # --------------------------------------
    # 2. HISTORICAL SALES LAGS
    # --------------------------------------

    grouped = df.groupby("product_id")["units_sold"]

    df["lag_1"] = grouped.shift(1)

    df["lag_7"] = grouped.shift(7)

    df["lag_14"] = grouped.shift(14)

    df["lag_21"] = grouped.shift(21)

    df["lag_28"] = grouped.shift(28)

    # --------------------------------------
    # 3. ROLLING AVERAGES
    # --------------------------------------

    df["rolling_mean_7"] = grouped.transform(
        lambda x: x.shift(1).rolling(7).mean()
    )

    df["rolling_mean_14"] = grouped.transform(
        lambda x: x.shift(1).rolling(14).mean()
    )

    df["rolling_mean_28"] = grouped.transform(
        lambda x: x.shift(1).rolling(28).mean()
    )

    # --------------------------------------
    # 4. SALES VOLATILITY
    # --------------------------------------

    df["rolling_std_7"] = grouped.transform(
        lambda x: x.shift(1).rolling(7).std()
    )

    df["rolling_std_28"] = grouped.transform(
        lambda x: x.shift(1).rolling(28).std()
    )

    # --------------------------------------
    # 5. SAME WEEKDAY SALES PATTERN
    # --------------------------------------

    df["same_weekday_mean_4"] = (
        df["lag_7"]
        + df["lag_14"]
        + df["lag_21"]
        + df["lag_28"]
    ) / 4

    # --------------------------------------
    # 6. SALES TREND
    # --------------------------------------

    df["sales_trend_ratio"] = (
        df["rolling_mean_7"]
        / (df["rolling_mean_28"] + 0.000001)
    )

    # --------------------------------------
    # 7. MODEL FEATURES
    # --------------------------------------

    features = [

        # Product and event information
        "product_code",
        "event_code",

        # Calendar
        "day",
        "month",
        "day_of_week",
        "day_of_year",
        "is_weekend",

        # Promotions
        "promotion_active",

        # Historical sales
        "lag_1",
        "lag_7",
        "lag_14",
        "lag_21",
        "lag_28",

        # Rolling averages
        "rolling_mean_7",
        "rolling_mean_14",
        "rolling_mean_28",

        # Sales volatility
        "rolling_std_7",
        "rolling_std_28",

        # Weekly patterns
        "same_weekday_mean_4",

        # Sales trend
        "sales_trend_ratio"
    ]

    # Remove rows without sufficient historical data
    df = df.dropna(
        subset=features
    ).copy()

    X = df[features].astype(float)

    y = df["units_sold"]

    dates = df["date"]

    products = df["product_id"]

    return (
        X,
        y,
        dates,
        products,
        product_mapping,
        event_mapping
    )


# ==========================================
# RANDOM FOREST MODEL
# ==========================================

def create_model():

    model = RandomForestRegressor(

        n_estimators=100,

        max_depth=15,

        random_state=42,

        n_jobs=-1

    )

    return model


# ==========================================
# TRAINING AND VALIDATION
# ==========================================

def train_model():

    print("\nLoading training dataset...")

    df = load_training_data()

    print("\nApplying advanced feature engineering...")

    (
        X,
        y,
        dates,
        products,
        product_mapping,
        event_mapping
    ) = create_features(df)

    print("\nFEATURE ENGINEERING COMPLETED")

    print("Total features:", len(X.columns))

    print("Training samples:", len(X))

    print("\nFeatures used:")

    for feature in X.columns:

        print("-", feature)

    # --------------------------------------
    # CHRONOLOGICAL DATA SPLIT
    # --------------------------------------

    unique_dates = sorted(
        dates.unique()
    )

    total_dates = len(unique_dates)

    train_index = int(total_dates * 0.70)

    test_index = int(total_dates * 0.85)

    validation_start = unique_dates[train_index]

    test_start = unique_dates[test_index]

    train_mask = dates < validation_start

    validation_mask = (
        (dates >= validation_start)
        & (dates < test_start)
    )

    final_train_mask = dates < test_start

    X_train = X.loc[train_mask]

    y_train = y.loc[train_mask]

    X_validation = X.loc[validation_mask]

    y_validation = y.loc[validation_mask]

    X_final_train = X.loc[final_train_mask]

    y_final_train = y.loc[final_train_mask]

    validation_products = products.loc[
        validation_mask
    ].values

    print("\nDATA SPLIT")

    print("=" * 45)

    print("Training records:", len(X_train))

    print("Validation records:", len(X_validation))

    print("Final training records:", len(X_final_train))

    print("Validation starts from:", validation_start)

    print("Final test starts from:", test_start)

    # --------------------------------------
    # TRAIN VALIDATION MODEL
    # --------------------------------------

    print("\nTraining Random Forest model...")

    validation_model = create_model()

    validation_model.fit(
        X_train,
        y_train
    )

    validation_predictions = validation_model.predict(
        X_validation
    )

    # --------------------------------------
    # VALIDATION COMPARISON
    # --------------------------------------

    print("\nComparing forecasting methods...")

    validation_actual = y_validation.values

    average_predictions = X_validation[
        "rolling_mean_7"
    ].values

    product_method_mapping = {}

    product_results = []

    for product_id in sorted(
        set(validation_products)
    ):

        mask = (
            validation_products == product_id
        )

        actual = validation_actual[mask]

        rf_pred = validation_predictions[mask]

        avg_pred = average_predictions[mask]

        rf_mae = mean_absolute_error(
            actual,
            rf_pred
        )

        avg_mae = mean_absolute_error(
            actual,
            avg_pred
        )

        best_method = (
            "Random Forest"
            if rf_mae < avg_mae
            else "7-Day Average"
        )

        product_method_mapping[
            product_id
        ] = best_method

        product_results.append({

            "product_id": product_id,

            "RF_MAE": round(rf_mae, 3),

            "Average_MAE": round(avg_mae, 3),

            "Selected_Method": best_method

        })

    validation_report = pd.DataFrame(
        product_results
    )

    print("\nADVANCED MODEL VALIDATION RESULTS")

    print("=" * 65)

    print(
        validation_report.to_string(
            index=False
        )
    )

    print("\nSELECTED METHOD DISTRIBUTION")

    print("=" * 45)

    print(
        validation_report[
            "Selected_Method"
        ].value_counts()
    )

    # --------------------------------------
    # FINAL MODEL TRAINING
    # --------------------------------------

    print(
        "\nRetraining Random Forest using training + validation data..."
    )

    final_model = create_model()

    final_model.fit(
        X_final_train,
        y_final_train
    )

    # --------------------------------------
    # SAVE MODEL BUNDLE
    # --------------------------------------

    model_bundle = {

        "model": final_model,

        "product_mapping": product_mapping,

        "event_mapping": event_mapping,

        "product_method_mapping": product_method_mapping,

        "features": list(X.columns),

        "validation_start": str(validation_start),

        "test_cutoff": str(test_start),

        "feature_version": "advanced_v2"

    }

    joblib.dump(
        model_bundle,
        MODEL_PATH
    )

    print("\nADVANCED MODEL TRAINING COMPLETED")

    print("=" * 50)

    print("Feature version: advanced_v2")

    print("Total features:", len(X.columns))

    print("Model saved successfully!")

    print("Location:", MODEL_PATH)

    print("\nFinal test data remains untouched.")

    print("\nTraining process completed successfully!")


if __name__ == "__main__":

    train_model()
