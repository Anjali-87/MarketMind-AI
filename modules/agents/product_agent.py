
import pandas as pd
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[2]

CATALOG_PATH = (
    PROJECT_ROOT / "data" / "datasets" / "product_catalog.csv"
)


def load_product_catalog():
    """Load the demonstration product catalogue."""

    if not CATALOG_PATH.exists():
        raise FileNotFoundError(
            f"Product catalogue not found: {CATALOG_PATH}"
        )

    df = pd.read_csv(CATALOG_PATH)

    required_columns = [
        "product_id",
        "product_name",
        "category",
        "brand",
        "price",
        "rating",
        "stock",
        "seller",
        "delivery_days",
        "warranty_months",
        "specifications"
    ]

    missing = [
        column for column in required_columns
        if column not in df.columns
    ]

    if missing:
        raise ValueError(
            f"Missing catalogue columns: {missing}"
        )

    return df


def search_products(
    keyword=None,
    category=None,
    max_price=None,
    min_rating=None
):
    """Filter products using deterministic conditions."""

    df = load_product_catalog()

    if keyword:
        keyword = keyword.strip().lower()

        if keyword:
            searchable = (
                df["product_name"].astype(str).str.lower()
                + " "
                + df["brand"].astype(str).str.lower()
                + " "
                + df["specifications"].astype(str).str.lower()
            )

            df = df[searchable.str.contains(keyword, regex=False)]

    if category:
        df = df[
            df["category"].str.lower() == category.strip().lower()
        ]

    if max_price is not None:
        df = df[df["price"] <= float(max_price)]

    if min_rating is not None:
        df = df[df["rating"] >= float(min_rating)]

    return df.sort_values(
        by=["rating", "price"],
        ascending=[False, True]
    ).reset_index(drop=True)


def compare_prices(product_name):
    """Compare seller prices for the same product."""

    if not product_name or not product_name.strip():
        raise ValueError("Enter a product name.")

    df = load_product_catalog()

    matches = df[
        df["product_name"].str.lower()
        == product_name.strip().lower()
    ].copy()

    if matches.empty:
        return matches

    return matches.sort_values(
        by="price",
        ascending=True
    ).reset_index(drop=True)


def get_product_recommendation(
    keyword=None,
    category=None,
    max_price=None,
    min_rating=None
):
    """Generate a simple product recommendation."""

    results = search_products(
        keyword=keyword,
        category=category,
        max_price=max_price,
        min_rating=min_rating
    )

    if results.empty:
        return {
            "status": "No products found",
            "recommendation": None,
            "products": results,
            "data_source": "Synthetic demonstration catalogue"
        }

    best = results.iloc[0]

    return {
        "status": "Products found",
        "recommendation": {
            "product_id": best["product_id"],
            "product_name": best["product_name"],
            "brand": best["brand"],
            "price": float(best["price"]),
            "rating": float(best["rating"]),
            "seller": best["seller"],
            "stock": int(best["stock"]),
            "delivery_days": int(best["delivery_days"]),
            "warranty_months": int(best["warranty_months"]),
            "specifications": best["specifications"]
        },
        "products": results,
        "data_source": "Synthetic demonstration catalogue"
    }


if __name__ == "__main__":

    print("\nMARKETMIND AI - PRODUCT DISCOVERY AGENT")

    keyword = input(
        "\nEnter product keyword (example: headphones): "
    ).strip()

    max_price_input = input(
        "Maximum price (press Enter to skip): "
    ).strip()

    min_rating_input = input(
        "Minimum rating (press Enter to skip): "
    ).strip()

    max_price = (
        float(max_price_input)
        if max_price_input else None
    )

    min_rating = (
        float(min_rating_input)
        if min_rating_input else None
    )

    result = get_product_recommendation(
        keyword=keyword,
        max_price=max_price,
        min_rating=min_rating
    )

    print("\nSEARCH RESULTS")
    print("-" * 60)

    if result["products"].empty:
        print("No matching products found.")

    else:
        columns = [
            "product_id",
            "product_name",
            "brand",
            "price",
            "rating",
            "stock",
            "seller",
            "delivery_days"
        ]

        print(result["products"][columns].to_string(index=False))

        print("\nTOP RECOMMENDATION")
        print("-" * 60)
        print(result["recommendation"])

    print("\nDATA SOURCE:", result["data_source"])
