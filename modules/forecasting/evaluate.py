
import pandas as pd
import numpy as np
import joblib

from pathlib import Path
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

from modules.forecasting.data_preprocessing import prepare_data
from modules.forecasting.train import create_features


PROJECT_ROOT = Path(__file__).resolve().parents[2]

MODEL_PATH = PROJECT_ROOT / "models" / "demand_forecasting_model.pkl"
REPORT_DIR = PROJECT_ROOT / "reports"

REPORT_DIR.mkdir(parents=True, exist_ok=True)

REPORT_PATH = REPORT_DIR / "forecast_evaluation.csv"
PRODUCT_REPORT_PATH = REPORT_DIR / "product_performance.csv"


def calculate_metrics(actual, predicted):

    return {
        "MAE": mean_absolute_error(actual, predicted),
        "RMSE": np.sqrt(mean_squared_error(actual, predicted)),
        "R2": r2_score(actual, predicted)
    }


def evaluate_model():

    print("\nLoading trained hybrid model...")

    bundle = joblib.load(MODEL_PATH)

    model = bundle["model"]

    product_method_mapping = bundle["product_method_mapping"]

    print("Model loaded successfully!")

    print("\nPreparing evaluation dataset...")

    df = prepare_data()

    X, y, dates, products, _, _ = create_features(df)

    cutoff_date = pd.Timestamp(bundle["test_cutoff"])

    test_mask = dates >= cutoff_date

    X_test = X.loc[test_mask]
    y_test = y.loc[test_mask]

    test_dates = dates.loc[test_mask]
    test_products = products.loc[test_mask]

    actual = y_test.values

    print("\nFINAL TEST DATA")
    print("=" * 50)

    print("Test records:", len(X_test))
    print("Test starts from:", cutoff_date.date())
    print("Products:", test_products.nunique())

    # Random Forest predictions
    rf_predictions = model.predict(X_test)

    # Baseline predictions
    previous_day = X_test["lag_1"].values

    previous_week = X_test["lag_7"].values

    average_predictions = X_test[
        "rolling_mean_7"
    ].values

    # Hybrid predictions using validation-selected methods
    hybrid_predictions = []

    for product_id, rf_pred, avg_pred in zip(
        test_products.values,
        rf_predictions,
        average_predictions
    ):

        selected_method = product_method_mapping.get(
            product_id,
            "7-Day Average"
        )

        if selected_method == "Random Forest":
            hybrid_predictions.append(rf_pred)
        else:
            hybrid_predictions.append(avg_pred)

    hybrid_predictions = np.array(hybrid_predictions)

    # Overall comparison
    results = {
        "Random Forest": calculate_metrics(
            actual, rf_predictions
        ),

        "Previous Day": calculate_metrics(
            actual, previous_day
        ),

        "Previous Week": calculate_metrics(
            actual, previous_week
        ),

        "7-Day Average": calculate_metrics(
            actual, average_predictions
        ),

        "Hybrid Model": calculate_metrics(
            actual, hybrid_predictions
        )
    }

    comparison = pd.DataFrame(results).T

    print("\nFINAL FORECASTING MODEL COMPARISON")
    print("=" * 65)

    print(comparison.round(3).to_string())

    best_method = comparison["MAE"].idxmin()

    print("\nBest method by MAE:", best_method)

    # Save detailed predictions
    evaluation_report = pd.DataFrame({
        "date": test_dates.values,
        "product_id": test_products.values,
        "actual_sales": actual,
        "random_forest_prediction": rf_predictions,
        "previous_day_prediction": previous_day,
        "previous_week_prediction": previous_week,
        "seven_day_average_prediction": average_predictions,
        "hybrid_prediction": hybrid_predictions
    })

    evaluation_report.to_csv(
        REPORT_PATH,
        index=False
    )

    print("\nDetailed evaluation saved:", REPORT_PATH)

    # Product-wise evaluation
    product_results = []

    for product_id in sorted(test_products.unique()):

        mask = test_products.values == product_id

        product_actual = actual[mask]

        product_rf = rf_predictions[mask]

        product_average = average_predictions[mask]

        product_hybrid = hybrid_predictions[mask]

        product_method = product_method_mapping.get(
            product_id,
            "7-Day Average"
        )

        rf_metrics = calculate_metrics(
            product_actual, product_rf
        )

        average_metrics = calculate_metrics(
            product_actual, product_average
        )

        hybrid_metrics = calculate_metrics(
            product_actual, product_hybrid
        )

        product_results.append({
            "product_id": product_id,
            "records": len(product_actual),
            "selected_method": product_method,
            "RF_MAE": rf_metrics["MAE"],
            "Average_MAE": average_metrics["MAE"],
            "Hybrid_MAE": hybrid_metrics["MAE"],
            "Hybrid_RMSE": hybrid_metrics["RMSE"]
        })

    product_report = pd.DataFrame(product_results)

    print("\nPRODUCT-WISE HYBRID PERFORMANCE")
    print("=" * 75)

    print(product_report.round(3).to_string(index=False))

    product_report.to_csv(
        PRODUCT_REPORT_PATH,
        index=False
    )

    print("\nProduct report saved:", PRODUCT_REPORT_PATH)

    print("\nHYBRID MODEL EVALUATION COMPLETED!")


if __name__ == "__main__":
    evaluate_model()
