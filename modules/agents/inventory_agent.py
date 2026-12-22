
def run_inventory_agent(
    current_stock,
    forecast,
    lead_time_days=7,
    safety_stock=0
):
    """Analyse inventory using predicted demand."""

    if current_stock < 0:
        raise ValueError("Current stock cannot be negative.")

    if lead_time_days < 1:
        raise ValueError("Lead time must be at least one day.")

    if safety_stock < 0:
        raise ValueError("Safety stock cannot be negative.")

    if forecast.empty:
        raise ValueError("Forecast data is empty.")
        if lead_time_days > len(forecast):
    raise ValueError("Forecast period must cover the supplier lead time.")

    forecast_days = forecast["predicted_units"].tolist()

    lead_time_demand = sum(
        forecast_days[:lead_time_days]
    )

    average_daily_demand = (
        sum(forecast_days) / len(forecast_days)
    )

    if average_daily_demand > 0:
        stock_coverage_days = current_stock / average_daily_demand
    else:
        stock_coverage_days = None

    reorder_point = lead_time_demand + safety_stock

    reorder_quantity = max(
        0,
        reorder_point - current_stock
    )

    if current_stock <= lead_time_demand:
        inventory_status = "Critical"
    elif current_stock <= reorder_point:
        inventory_status = "Low"
    else:
        inventory_status = "Sufficient"

    return {
        "agent": "Inventory Agent",
        "current_stock": round(float(current_stock), 2),
        "lead_time_days": lead_time_days,
        "lead_time_demand": round(lead_time_demand, 2),
        "safety_stock": round(float(safety_stock), 2),
        "reorder_point": round(reorder_point, 2),
        "reorder_quantity": round(reorder_quantity, 2),
        "stock_coverage_days": (
            round(stock_coverage_days, 2)
            if stock_coverage_days is not None else None
        ),
        "inventory_status": inventory_status
    }
