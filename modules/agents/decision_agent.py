
def run_decision_agent(sales_result, demand_result, inventory_result):
    """Generate business recommendations from agent results."""

    recommendations = []

    trend = sales_result["sales_trend"]
    inventory_status = inventory_result["inventory_status"]

    total_demand = demand_result["total_predicted_demand"]
    reorder_quantity = inventory_result["reorder_quantity"]

    if inventory_status == "Critical":
        recommendations.append(
            "Urgently replenish inventory to prevent a potential stockout."
        )

    elif inventory_status == "Low":
        recommendations.append(
            "Plan inventory replenishment soon."
        )

    else:
        recommendations.append(
            "Current inventory is sufficient for the estimated lead-time demand."
        )

    if trend == "Increasing":
        recommendations.append(
            "Sales are increasing. Monitor demand and consider additional stock."
        )

    elif trend == "Decreasing":
        recommendations.append(
            "Sales are decreasing. Avoid unnecessary overstocking."
        )

    else:
        recommendations.append(
            "Sales are relatively stable. Maintain normal inventory planning."
        )

    if reorder_quantity > 0:
        recommendations.append(
            f"Suggested replenishment quantity: {reorder_quantity:.2f} units."
        )

    return {
        "agent": "Decision Agent",
        "predicted_demand": total_demand,
        "sales_trend": trend,
        "inventory_status": inventory_status,
        "recommended_reorder_quantity": reorder_quantity,
        "recommendations": recommendations
    }
