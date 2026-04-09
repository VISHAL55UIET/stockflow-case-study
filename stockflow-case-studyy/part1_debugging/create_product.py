from decimal import Decimal
from flask import request, jsonify
from sqlalchemy.exc import IntegrityError

@app.route('/api/products', methods=['POST'])
def create_product():
    data = request.json

    try:
        required_fields = ['name', 'sku']
        for field in required_fields:
            if field not in data:
                return {"error": f"{field} is required"}, 400

        price = Decimal(str(data.get('price', 0)))
        if price < 0:
            return {"error": "Price cannot be negative"}, 400

        initial_qty = data.get('initial_quantity', 0)
        if initial_qty < 0:
            return {"error": "Quantity cannot be negative"}, 400

        product = Product(
            name=data['name'],
            sku=data['sku'],
            price=price
        )
        db.session.add(product)
        db.session.flush() 

        if 'warehouse_id' in data:
            inventory = Inventory(
                product_id=product.id,
                warehouse_id=data['warehouse_id'],
                quantity=initial_qty
            )
            db.session.add(inventory)

        db.session.commit()

        return {
            "message": "Product created",
            "product_id": product.id
        }, 201

    except IntegrityError:
        db.session.rollback()
        return {"error": "SKU must be unique"}, 400

    except Exception as e:
        db.session.rollback()
        return {"error": str(e)}, 500