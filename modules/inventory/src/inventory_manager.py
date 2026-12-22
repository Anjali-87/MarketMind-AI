import pandas as pd

def load_inventory():
    file_path = "inventory/data/inventory.csv"

    try:
        df = pd.read_csv(file_path)
        print("Inventory loaded successfully!")
        return df
    except FileNotFoundError:
        print("Inventory CSV file not found!")
        return None


if __name__ == "__main__":
    inventory = load_inventory()

    if inventory is not None:
        print(inventory)