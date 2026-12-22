# Inventory Management Module

## Project Description

The Inventory Management Module is part of the
E-commerce Marketplace project.

It helps manage product stock, identify low-stock
products, generate stock alerts and recommend
reorder quantities.

## Features

1. Inventory data loading using CSV.
2. Inventory validation.
3. Total product analysis.
4. Low-stock identification.
5. Automatic stock alerts.
6. Reorder recommendations.

## Technologies Used

- Python
- Pandas
- CSV
- Pytest

## Project Structure

- data: Inventory CSV file
- src: Python source code
- tests: Testing files
- docs: Documentation
- main.py: Main execution file

## Installation

```bash
python -m pip install pandas pytest
```

## Execution

Run from the MarketMind-AI folder:

```bash
python -m modules.inventory.main
```

## Testing

```bash
python -m pytest modules/inventory/tests -v
```

## Output

The module displays:
- Total products
- Total available stock
- Low-stock products
- Stock alerts
- Reorder recommendations
-