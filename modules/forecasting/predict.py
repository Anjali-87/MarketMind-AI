
import joblib
import pandas as pd

from pathlib import Path
from datetime import timedelta


PROJECT_ROOT = Path(__file__).resolve().parents[2]

MODEL_PATH = PROJECT_ROOT / "models" / "demand_forecasting_model.pkl"
REPORT_DIR = PROJECT_ROOT / "reports"

REQUIRED_FEATURES = [
    "product_code",
    "event_code",
    "day",
    "month",
    "day_of_week",
    "day_of_year",
    "is_weekend",
    "promotion_active",
    "lag_1",
    "lag_7",
    "lag_14",
    "lag_21",
    "lag_28",
    "rolling_mean_7",
    "rolling_mean_14",
    "rolling_mean_28",
    "rolling_std_7",
    "rolling_std_28",
    "same_weekday_mean_4",
    "sales_trend_ratio"
]


def load_model():

    if not MODEL_PATH.exists():
        raise FileNotFoundError(
            "Trained model not found. Run train.py first."
        )

    bundle = joblib.load(MODEL_PATH)

    if bundle.get("feature_version") != "advanced_v2":
        raise ValueError(
            "Wrong model version. Train the Advanced V2 model first."
        )

    if bundle["features"] != REQUIRED_FEATURES:
        raise ValueError(
            "Model feature list does not match predict.py."
        )

    return bundle


def prepare_product_history(product_id):

    from modules.forecasting.data_preprocessing import prepare_data

    df = prepare_data()

    product_data = df[
        df["product_id"] == product_id
    ].copy()

    if product_data.empty:
        raise ValueError(
            f"Product {product_id} not found."
        )

    product_data = product_data.sort_values(
        "date"
    ).reset_index(drop=True)

    return product_data


def create_prediction_features(
    forecast_date,
    sales_history,
    product_code,
    event_code,
    promotion
):

    sales = pd.Series(sales_history, dtype=float)

    lag_1 = sales.iloc[-1]
    lag_7 = sales.iloc[-7]
    lag_14 = sales.iloc[-14]
    lag_21 = sales.iloc[-21]
    lag_28 = sales.iloc[-28]

    rolling_mean_7 = sales.iloc[-7:].mean()
    rolling_mean_14 = sales.iloc[-14:].mean()
    rolling_mean_28 = sales.iloc[-28:].mean()

    rolling_std_7 = sales.iloc[-7:].std()
    rolling_std_28 = sales.iloc[-28:].std()

    same_weekday_mean_4 = (
        lag_7 + lag_14 + lag_21 + lag_28
    ) / 4

    sales_trend_ratio = (
        rolling_mean_7 / (rolling_mean_28 + 0.000001)
    )

    features = {
        "product_code": product_code,
        "event_code": event_code,
        "day": forecast_date.day,
        "month": forecast_date.month,
        "day_of_week": forecast_date.day_of_week,
        "day_of_year": forecast_date.day_of_year,
        "is_weekend": int(forecast_date.day_of_week >= 5),
        "promotion_active": int(promotion),
        "lag_1": lag_1,
        "lag_7": lag_7,
        "lag_14": lag_14,
        "lag_21": lag_21,
        "lag_28": lag_28,
        "rolling_mean_7": rolling_mean_7,
        "rolling_mean_14": rolling_mean_14,
        "rolling_mean_28": rolling_mean_28,
        "rolling_std_7": rolling_std_7,
        "rolling_std_28": rolling_std_28,
        "same_weekday_mean_4": same_weekday_mean_4,
        "sales_trend_ratio": sales_trend_ratio
    }

    return pd.DataFrame(
        [features],
        columns=REQUIRED_FEATURES
    )


def predict_demand(product_id, days=7):

    if not isinstance(days, int) or days < 1 or days > 90:
        raise ValueError(
            "Forecast days must be between 1 and 90."
        )

    bundle = load_model()

    model = bundle["model"]
    product_mapping = bundle["product_mapping"]
    event_mapping = bundle["event_mapping"]

    if product_id not in product_mapping:
        raise ValueError(
            f"Product {product_id} was not included in training."
        )

    history = prepare_product_history(product_id)

    sales_history = (
        history["units_sold"].astype(float).tolist()
    )

    if len(sales_history) < 28:
        raise ValueError(
            "At least 28 historical sales records are required."
        )

    last_date = history["date"].max()

    last_event = str(
        history.iloc[-1]["seasonal_event"]
    )

    if last_event not in event_mapping:
        raise ValueError(
            f"Unknown seasonal event: {last_event}"
        )

    promotion = bool(
        history.iloc[-1]["promotion_active"]
    )

    predictions = []

    for step in range(1, days + 1):

        forecast_date = last_date + timedelta(days=step)

        input_data = create_prediction_features(
            forecast_date=forecast_date,
            sales_history=sales_history,
            product_code=product_mapping[product_id],
            event_code=event_mapping[last_event],
            promotion=promotion
        )

        predicted_sales = float(
            model.predict(input_data)[0]
        )

        predicted_sales = max(0.0, predicted_sales)

        predictions.append({
            "date": forecast_date,
            "product_id": product_id,
            "predicted_units": round(predicted_sales, 2)
        })

        # Use today's prediction as history for the next forecast.
        sales_history.append(predicted_sales)

    forecast_df = pd.DataFrame(predictions)

    REPORT_DIR.mkdir(parents=True, exist_ok=True)

    output_path = REPORT_DIR / "future_demand_forecast.csv"

    forecast_df.to_csv(output_path, index=False)

    print("\nFUTURE DEMAND FORECAST")
    print("=" * 45)

    print(f"Product ID: {product_id}")
    print(f"Forecast period: {days} days")
    print(f"Starting date: {forecast_df.iloc[0]['date'].date()}")
    print(f"Ending date: {forecast_df.iloc[-1]['date'].date()}")

    print("\nForecast results:")
    print(forecast_df.to_string(index=False))

    print(
        "\nTotal predicted demand:",
        round(forecast_df["predicted_units"].sum(), 2)
    )

    print(
        "\nAverage daily predicted demand:",
        round(forecast_df["predicted_units"].mean(), 2)
    )

    print(f"\nForecast saved to: {output_path}")

    return forecast_df


if __name__ == "__main__":

    product = input(
        "Enter product ID (example P001): "
    ).strip().upper()

    try:
        days = int(
            input("Enter forecast days (1-90): ")
        )

        predict_demand(product, days)

    except (ValueError, FileNotFoundError) as error:
        print(f"\nERROR: {error}")
