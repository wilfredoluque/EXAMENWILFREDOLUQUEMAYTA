from flask import Flask, jsonify, request

app = Flask(__name__)

# Lista inicial de productos
productos = [
    {"id": 1, "nombre": "Laptop", "precio": 5500},
    {"id": 2, "nombre": "Mouse", "precio": 150},
    {"id": 3, "nombre": "Teclado", "precio": 250}
]

@app.route("/")
def index():
    return "Bienvenido al sistema de productos"

@app.route("/acerca")
def acerca():
    return jsonify({
        "aplicacion": "Gestión de Productos",
        "version": 1.0,
        "autor": "Wilfredo Luque"
    })

@app.route("/productos", methods=["GET"])
def get_productos():
    return jsonify(productos)

@app.route("/productos/<int:id>", methods=["GET"])
def get_producto(id):
    for p in productos:
        if p["id"] == id:
            return jsonify(p)
    return jsonify({"error": "Producto no encontrado"})

@app.route("/productos", methods=["POST"])
def add_producto():
    nuevo = request.get_json()
    nuevo_id = max([p["id"] for p in productos]) + 1 if productos else 1
    nuevo["id"] = nuevo_id
    productos.append(nuevo)
    return jsonify({"mensaje": "Producto agregado correctamente"})

@app.route("/productos/<int:id>", methods=["DELETE"])
def delete_producto(id):
    for p in productos:
        if p["id"] == id:
            productos.remove(p)
            return jsonify({"mensaje": "Producto eliminado correctamente"})
    return jsonify({"error": "Producto no encontrado"})

if __name__ == "__main__":
    app.run(debug=True, port=5000)
