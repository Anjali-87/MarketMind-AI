
from modules.forecasting.predict import predict_demand


def run_demand_agent(product_id, forecast_days=7):
    """Generate future demand predictions for a product."""

    forecast = predict_demand(product_id, forecast_days)

    total_demand = float(forecast["predicted_units"].sum())
    average_demand = float(forecast["predicted_units"].mean())

    return {
        "agent": "Demand Agent",
        "product_id": product_id,
        "forecast_days": forecast_days,
        "total_predicted_demand": round(total_demand, 2),
        "average_daily_demand": round(average_demand, 2),
        "forecast": forecast
    }
