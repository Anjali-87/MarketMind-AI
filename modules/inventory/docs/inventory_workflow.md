# Inventory Management Workflow

## Workflow Steps

### 1. Load Inventory
Read product information from inventory.csv.

### 2. Validate Inventory
Check required columns and identify invalid
or missing values.

### 3. Analyse Inventory
Calculate total products and available stock.

### 4. Identify Low Stock
Compare product quantity with reorder level.

### 5. Generate Stock Alerts
Display alerts for products requiring restocking.

### 6. Replenishment
Calculate recommended reorder quantities.

## Workflow Diagram

```text
Start
  |
  v
Load Inventory CSV
  |
  v
Validate Inventory
  |
  v
Analyse Stock
  |
  v
Check Reorder Level
  |
  v
Generate Stock Alerts
  |
  v
Recommend Reorder
  |
  v
Display Results
  |
  v
End
