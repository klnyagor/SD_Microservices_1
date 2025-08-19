# app.py
from flask import Flask, jsonify

app = Flask(__name__)

# Dados simulados em memória
users = [
    {"id": 1, "name": "João"},
    {"id": 2, "name": "Maria"}
]

orders = [
    {"id": 101, "user_id": 1, "item": "Livro"},
    {"id": 102, "user_id": 2, "item": "Notebook"}
]

@app.route("/users")
def get_users():
    return jsonify(users)

@app.route("/orders")
def get_orders():
    # 🧠 A lógica de agregação está toda no mesmo serviço
    enriched_orders = []
    for order in orders:
        user = next((u for u in users if u["id"] == order["user_id"]), None)
        if user:
            enriched_orders.append({
                "order_id": order["id"],
                "user_name": user["name"],
                "item": order["item"]
            })
    return jsonify(enriched_orders)

if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=True)