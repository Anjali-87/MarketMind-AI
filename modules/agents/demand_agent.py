
from modules.forecasting.predict import predict_demand


def run_demand_agent(product_id, forecast_days=7):
    """Generate demand forecasts for a product."""

    product_id = str(product_id).strip().upper()

    if not product_id:
        raise ValueError("Product ID cannot be empty.")

    forecast_days = int(forecast_days)

    if not 1 <= forecast_days <= 90:
        raise ValueError("Forecast days must be between 1 and 90.")

    # Pass arguments positionally to match predict_demand().
    forecast = predict_demand(product_id, forecast_days)

    if forecast is None or forecast.empty:
        raise ValueError("No forecast was generated.")

    if "predicted_units" not in forecast.columns:
        raise ValueError("Forecast is missing predicted_units.")

    total_demand = float(forecast["predicted_units"].sum())
    average_demand = float(forecast["predicted_units"].mean())

    return {
        "agent": "Demand Forecasting Agent",
        "product_id": product_id,
        "forecast_days": forecast_days,
        "total_predicted_demand": round(total_demand, 2),
        "average_daily_demand": round(average_demand, 2),
        "forecast": forecast
    }


if __name__ == "__main__":
    try:
        product = input("Enter product ID (example P001): ").strip()
        days = int(input("Enter forecast days (1-90): "))

        result = run_demand_agent(product, days)

        print("\nDEMAND FORECAST RESULTS")
        print("=" * 50)
        print("Product ID:", result["product_id"])
        print("Forecast days:", result["forecast_days"])
        print("Total predicted demand:",
              result["total_predicted_demand"])
        print("Average daily demand:",
              result["average_daily_demand"])
        print("\nDaily Forecast:")
        print(result["forecast"].to_string(index=False))

    except Exception as error:
        print("\nDEMAND AGENT ERROR:", error)
