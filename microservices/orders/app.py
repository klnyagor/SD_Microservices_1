from flask import Flask, jsonify
import requests

app = Flask(__name__)

# Base de dados simulada
orders = [
    {"id": 101, "user_id": 1, "item": "Livro"},
    {"id": 102, "user_id": 2, "item": "Notebook"}
]

@app.route("/orders")
def get_orders():
    # Faz requisição ao serviço de usuários
    response = requests.get("http://users:5000/users")
    users = response.json()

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
    app.run(host="0.0.0.0", port=5001)
