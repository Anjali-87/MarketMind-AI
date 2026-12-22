import pandas as pd
import pytest

from modules.inventory.src.inventory_validation import validate_inventory
from modules.inventory.src.inventory_analysis import analyze_inventory


def test_inventory_validation():
    df = pd.DataFrame({
        "product_name": ["Laptop", "Mouse"],
        "quantity": [5, 20],
        "reorder_level": [10, 10]
    })

    assert validate_inventory(df) is True


def test_low_stock_analysis():
    df = pd.DataFrame({
        "product_name": ["Laptop", "Mouse"],
        "quantity": [5, 20],
        "reorder_level": [10, 10]
    })

    result = analyze_inventory(df)

    assert len(result) == 1
    assert result.iloc[0]["product_name"] == "Laptop"


def test_negative_quantity():
    df = pd.DataFrame({
        "product_name": ["Laptop"],
        "quantity": [-5],
        "reorder_level": [10]
    })

    with pytest.raises(ValueError):
        validate_inventory(df)


def test_missing_column():
    df = pd.DataFrame({
        "product_name": ["Laptop"],
        "quantity": [5]
    })

    with pytest.raises(ValueError):
        validate_inventory(df)