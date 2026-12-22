import pandas as pd
from pathlib import Path


# Locate the project dataset
PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATASET_PATH = (
    PROJECT_ROOT / "data" / "datasets" / "product_daily_sales.csv"
)


def load_dataset():
    """
    Load the daily product sales dataset.
    """

    if not DATASET_PATH.exists():
        raise FileNotFoundError(
            f"Dataset not found at: {DATASET_PATH}"
        )

    df = pd.read_csv(DATASET_PATH)

    return df


def validate_dataset(df):
    """
    Check whether the dataset contains valid sales records.
    """

    required_columns = [
        "date",
        "product_id",
        "units_sold",
        "promotion_active",
        "seasonal_event"
    ]

    # Check required columns
    for column in required_columns:
        if column not in df.columns:
            raise ValueError(
                f"Missing required column: {column}"
            )

    # Convert date column
    df["date"] = pd.to_datetime(
        df["date"], errors="raise"
    )

    # Convert sales values to numeric
    df["units_sold"] = pd.to_numeric(
        df["units_sold"], errors="raise"
    )

    # Check missing values in important columns
    important_columns = [
        "date", "product_id", "units_sold"
    ]

    if df[important_columns].isnull().any().any():
        raise ValueError(
            "Missing values found in important columns."
        )

    # Check negative sales
    if (df["units_sold"] < 0).any():
        raise ValueError(
            "Negative sales values found."
        )

    # Check duplicate product-date records
    if df.duplicated(
        subset=["date", "product_id"]
    ).any():
        raise ValueError(
            "Duplicate product-date records found."
        )

    return df


def preprocess_dataset(df):
    """
    Prepare the dataset for forecasting.
    """

    # Fill missing seasonal events
    df["seasonal_event"] = (
        df["seasonal_event"].fillna("None")
    )

    # Ensure promotion values are boolean
    if not df["promotion_active"].isin(
        [True, False, 0, 1]
    ).all():
        raise ValueError(
            "Invalid values in promotion_active column."
        )

    df["promotion_active"] = (
        df["promotion_active"].astype(bool)
    )

    # Sort records by product and date
    df = df.sort_values(
        by=["product_id", "date"]
    ).reset_index(drop=True)

    return df


def prepare_data():
    """
    Complete preprocessing pipeline.
    """

    df = load_dataset()

    df = validate_dataset(df)

    df = preprocess_dataset(df)

    print("Dataset loaded successfully!")
    print("Total records:", len(df))
    print("Total products:", df["product_id"].nunique())

    print("\nDataset preview:")
    print(df.head())

    print("\nMissing values:")
    print(df.isnull().sum())

    return df


if __name__ == "__main__":
    prepare_data()