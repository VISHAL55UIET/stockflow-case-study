from datetime import datetime, timedelta
from sqlalchemy import func

@app.route('/api/companies/<int:company_id>/alerts/low-stock', methods=['GET'])
def low_stock_alerts(company_id):

    THRESHOLD_DAYS = 30
    recent_date = datetime.utcnow() - timedelta(days=THRESHOLD_DAYS)

    alerts = []
    results = db.session.query(
        Product.id,
        Product.name,
        Product.sku,
        Product.threshold,
        Inventory.warehouse_id,
        Warehouse.name,
        Inventory.quantity
    ).join(Inventory, Product.id == Inventory.product_id)\
     .join(Warehouse, Warehouse.id == Inventory.warehouse_id)\
     .filter(Product.company_id == company_id)\
     .all()

    for row in results:
        product_id, name, sku, threshold, warehouse_id, warehouse_name, quantity = row

      
        sales = db.session.query(
            func.sum(InventoryLog.quantity_change)
        ).filter(
            InventoryLog.product_id == product_id,
            InventoryLog.warehouse_id == warehouse_id,
            InventoryLog.change_type == 'SALE',
            InventoryLog.created_at >= recent_date
        ).scalar() or 0

        sales = abs(sales)

        if sales == 0:
            continue  

        avg_daily_sales = sales / THRESHOLD_DAYS

        if avg_daily_sales == 0:
            continue

        days_until_stockout = int(quantity / avg_daily_sales)

        if quantity <= threshold:
            # -------- Supplier --------
            supplier = db.session.query(Supplier)\
                .join(ProductSupplier)\
                .filter(ProductSupplier.product_id == product_id)\
                .first()

            alerts.append({
                "product_id": product_id,
                "product_name": name,
                "sku": sku,
                "warehouse_id": warehouse_id,
                "warehouse_name": warehouse_name,
                "current_stock": quantity,
                "threshold": threshold,
                "days_until_stockout": days_until_stockout,
                "supplier": {
                    "id": supplier.id if supplier else None,
                    "name": supplier.name if supplier else None,
                    "contact_email": supplier.contact_email if supplier else None
                }
            })

    return {
        "alerts": alerts,
        "total_alerts": len(alerts)
    }