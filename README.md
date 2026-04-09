#  StockFlow Case Study Solution

##  Overview

This repository contains my solution for the **StockFlow B2B Inventory Management System case study**.

The system is designed to handle:

* Multi-warehouse inventory tracking
* Supplier management
* Inventory change logging
* Low stock alerting system

---

## 🧩 Solution Breakdown
###  Part 1: Debugging & Fixes

* Fixed transaction handling (ensured atomic operations)
* Added input validation and error handling
* Enforced SKU uniqueness
* Improved price handling using `Decimal`
* Refactored product–warehouse relationship

📁 Code: `part1_debugging/create_product.py`

---

###  Part 2: Database Design

Designed a scalable schema supporting:

* Multi-company & multi-warehouse structure
* Inventory tracking per warehouse
* Inventory audit logs
* Supplier relationships (many-to-many)
* Bundle products (composite items)

Schema: `part2_database/schema.sql`

---

###  Part 3: Low Stock Alerts API

Implemented endpoint:

GET `/api/companies/{company_id}/alerts/low-stock`

Features:

* Dynamic low stock threshold per product
* Filters based on recent sales activity
* Handles multiple warehouses
* Calculates estimated days until stockout
* Includes supplier info for reordering
* 
 Code: `part3_api/low_stock_api.py`

---

##  Tech Stack

* Python (Flask)
* SQLAlchemy
* PostgreSQL (assumed)
* REST API design

---

##  Key Design Decisions

* Used **separate inventory table** for scalability
* Added **inventory_logs** for audit tracking
* Ensured **data consistency with transactions**
* Designed **many-to-many supplier mapping**
* Optimized queries using indexes

---

##  Assumptions

* SKU is globally unique across the platform
* Low stock threshold is stored per product
* Recent sales activity = last 30 days
* One primary supplier per product (for alerts)

---

##  Edge Cases Handled

* Missing or invalid input data
* Duplicate SKU creation
* Zero or no recent sales
* Missing supplier information
* Multi-warehouse inventory conflicts

---

##  How to Run

```bash
# Install dependencies
pip install -r requirements.txt

# Run API
python part3_api/low_stock_api.py
```

---

## Future Improvements

* Add caching (Redis) for faster alert responses
* Move heavy computations to async workers (Celery)
* Add pagination for large datasets
* Introduce role-based access control
* Support multi-currency pricing

---

## Final Notes

This solution focuses on **scalability, correctness, and real-world backend practices**.
Trade-offs and assumptions were made due to incomplete requirements and are documented above.

---

⭐ If reviewed, I’d be happy to walk through design decisions and improvements.
