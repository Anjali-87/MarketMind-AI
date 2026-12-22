from .src.inventory_manager import load_inventory
from .src.inventory_analysis import analyze_inventory
from .src.stock_alerts import generate_alerts
from .src.replenishment import recommend_reorder
from .src.inventory_validation import validate_inventory


def main():

    print("\nWELCOME TO INVENTORY MANAGEMENT")

    # Load inventory
    df = load_inventory()

    if df is None:
        return

    # Validate inventory
    validate_inventory(df)

    # Analyse inventory
    analyze_inventory(df)

    # Generate stock alerts
    generate_alerts(df)

    # Reorder recommendations
    recommend_reorder(df)


if __name__ == "__main__":
    main()