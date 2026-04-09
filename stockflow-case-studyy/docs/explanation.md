# Explanation

## Part 1: Debugging
- Fixed transaction issues using single commit
- Added validation for inputs
- Ensured SKU uniqueness
- Used Decimal for price precision
- Removed incorrect warehouse dependency from product

## Part 2: Database Design
- Used separate inventory table for multi-warehouse support
- Added inventory_logs for tracking changes
- Designed many-to-many relationship for suppliers
- Added bundle support

## Part 3: API Design
- Implemented low stock alerts based on threshold
- Considered recent sales activity (last 30 days)
- Calculated days until stockout
- Included supplier information

## Assumptions
- SKU is globally unique
- Threshold is stored per product
- Recent sales = last 30 days