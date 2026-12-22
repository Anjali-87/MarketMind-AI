
import pandas as pd
import numpy as np


def load_data(file_path):
    """Load e-commerce CSV dataset."""
    return pd.read_csv(file_path)


def sales_analytics(df):
    """Calculate sales and revenue analytics."""

    results = {}

    if "quantity" in df.columns:
        results["total_quantity"] = int(df["quantity"].sum())

    if "price" in df.columns and "quantity" in df.columns:
        results["total_revenue"] = float(
            (df["price"] * df["quantity"]).sum()
        )

    if "order_id" in df.columns:
        results["total_orders"] = int(
            df["order_id"].nunique()
        )

    return results


def top_selling_products(df):
    """Find top-selling products."""

    if "product_name" not in df.columns:
        return {"error": "product_name column missing"}

    if "quantity" not in df.columns:
        return {"error": "quantity column missing"}

    return (
        df.groupby("product_name")["quantity"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
        .to_dict()
    )


def seller_analytics(df):
    """Calculate seller performance."""

    if "seller_id" not in df.columns:
        return {"error": "seller_id column missing"}

    return (
        df.groupby("seller_id")
        .size()
        .sort_values(ascending=False)
        .to_dict()
    )


def monthly_sales_analytics(df):
    """Calculate monthly sales."""

    if "order_date" not in df.columns:
        return {"error": "order_date column missing"}

    if not {"price", "quantity"}.issubset(df.columns):
        return {"error": "price or quantity column missing"}

    data = df.copy()

    data["order_date"] = pd.to_datetime(
        data["order_date"], errors="coerce"
    )

    data["revenue"] = data["price"] * data["quantity"]

    data = data.dropna(subset=["order_date"])

    data["month"] = data["order_date"].dt.to_period("M").astype(str)

    return data.groupby("month")["revenue"].sum().to_dict()


def run_analytics(df):
    """Run all analytics."""

    return {
        "sales": sales_analytics(df),
        "top_products": top_selling_products(df),
        "seller_performance": seller_analytics(df),
        "monthly_sales": monthly_sales_analytics(df)
    }
