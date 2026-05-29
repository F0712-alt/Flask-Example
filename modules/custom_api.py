from flask import jsonify, request
from app import app  # Imports the core Flask instance from app.py

# In-memory data store for full CRUD tracking
products_db = [
    {"id": 1, "name": "Laptop", "price": 999.99},
    {"id": 2, "name": "Mouse", "price": 25.50}
]

# 1. READ ALL (GET) & CREATE (POST)
@app.route('/api/products', methods=['GET', 'POST'])
def handle_products():
    if request.method == 'GET':
        return jsonify(products_db), 200
        
    if request.method == 'POST':
        data = request.get_json()
        if not data or "name" not in data or "price" not in data:
            return jsonify({"error": "Missing name or price"}), 400
            
        new_product = {
            "id": len(products_db) + 1,
            "name": data.get("name"),
            "price": data.get("price")
        }
        products_db.append(new_product)
        return jsonify(new_product), 201

# 2. READ ONE (GET), UPDATE (PUT), & DELETE (DELETE)
@app.route('/api/products/<int:product_id>', methods=['GET', 'PUT', 'DELETE'])
def handle_single_product(product_id):
    product = next((p for p in products_db if p["id"] == product_id), None)
    if not product:
        return jsonify({"error": "Product not found"}), 404

    if request.method == 'GET':
        return jsonify(product), 200

    if request.method == 'PUT':
        data = request.get_json()
        product["name"] = data.get("name", product["name"])
        product["price"] = data.get("price", product["price"])
        return jsonify(product), 200

    if request.method == 'DELETE':
        products_db.remove(product)
        return jsonify({"message": "Product successfully deleted"}), 200
