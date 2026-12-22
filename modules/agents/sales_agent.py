
from modules.forecasting.data_preprocessing import prepare_data


def run_sales_agent(product_id):
    """Analyse historical sales performance."""

    df = prepare_data()

    product_data = df[
        df["product_id"] == product_id
    ].copy()

    if product_data.empty:
        raise ValueError(f"Product {product_id} not found.")

    product_data = product_data.sort_values("date")

    sales = product_data["units_sold"].astype(float)

    last_7 = sales.tail(7)
    last_28 = sales.tail(28)

    average_7 = float(last_7.mean())
    average_28 = float(last_28.mean())

    total_sales = float(sales.sum())

    if average_7 > average_28 * 1.05:
        trend = "Increasing"
    elif average_7 < average_28 * 0.95:
        trend = "Decreasing"
    else:
        trend = "Stable"

    return {
        "agent": "Sales Agent",
        "product_id": product_id,
        "total_historical_sales": round(total_sales, 2),
        "average_daily_sales_7_days": round(average_7, 2),
        "average_daily_sales_28_days": round(average_28, 2),
        "sales_trend": trend,
        "latest_sales_date": str(product_data["date"].max().date())
    }
