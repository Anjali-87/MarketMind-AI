
from modules.agents.demand_agent import run_demand_agent
from modules.agents.sales_agent import run_sales_agent
from modules.agents.inventory_agent import run_inventory_agent
from modules.agents.decision_agent import run_decision_agent


def run_marketmind_agents(
    product_id,
    current_stock,
    forecast_days=7,
    lead_time_days=7,
    safety_stock=0
):
    """Execute all MarketMind AI agents for one product."""

    print("\nMARKETMIND AI AGENT SYSTEM")
    print("=" * 50)

    print("\n1. Running Demand Agent...")
    demand_result = run_demand_agent(
        product_id,
        forecast_days
    )

    print("\n2. Running Sales Agent...")
    sales_result = run_sales_agent(product_id)

    print("\n3. Running Inventory Agent...")
    inventory_result = run_inventory_agent(
        current_stock=current_stock,
        forecast=demand_result["forecast"],
        lead_time_days=lead_time_days,
        safety_stock=safety_stock
    )

    print("\n4. Running Decision Agent...")
    decision_result = run_decision_agent(
        sales_result,
        demand_result,
        inventory_result
    )

    results = {
        "product_id": product_id,
        "demand_analysis": {
            key: value
            for key, value in demand_result.items()
            if key != "forecast"
        },
        "sales_analysis": sales_result,
        "inventory_analysis": inventory_result,
        "business_decision": decision_result
    }

    print("\nFINAL MARKETMIND ANALYSIS")
    print("=" * 50)

    print("\nProduct:", product_id)
    print("Predicted demand:", demand_result["total_predicted_demand"])
    print("Sales trend:", sales_result["sales_trend"])
    print("Inventory status:", inventory_result["inventory_status"])
    print("Suggested reorder:", inventory_result["reorder_quantity"])

    print("\nRecommendations:")

    for recommendation in decision_result["recommendations"]:
        print("-", recommendation)

    return results


if __name__ == "__main__":

    product = input("Enter product ID (example P001): ").strip().upper()

    try:
        stock = float(input("Enter current stock quantity: "))
        days = int(input("Enter forecast days (1-90): "))
        lead_time = int(input("Enter supplier lead time in days: "))
        safety = float(input("Enter desired safety stock: "))

        run_marketmind_agents(
            product_id=product,
            current_stock=stock,
            forecast_days=days,
            lead_time_days=lead_time,
            safety_stock=safety
        )

    except (ValueError, FileNotFoundError) as error:
        print("\nERROR:", error)
