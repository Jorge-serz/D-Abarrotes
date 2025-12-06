from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import os

app = Flask(__name__, static_folder='static')
CORS(app)

app.config['SEND_FILE_MAX_AGE_DEFAULT'] = 0

productos = [
    {
        "id": 1,
        "nombre": "Arroz Súper Extra",
        "marca": "La Sierra",
        "precio": 20,
        "stock": 150,
        "presentacion": "Bolsa 1kg",
        "categoria": "Granos",
        "imagen": "https://images.unsplash.com/photo-1586201375761-83865001e31c?w=300"
    },
    {
        "id": 2,
        "nombre": "Azúcar Estándar",
        "marca": "Zulka",
        "precio": 18,
        "stock": 200,
        "presentacion": "Bolsa 1kg",
        "categoria": "Granos",
        "imagen": "https://images.unsplash.com/photo-1558642452-9d2a7deb7f62?w=300"
    },
    {
        "id": 3,
        "nombre": "Leche Entera",
        "marca": "Lala",
        "precio": 25,
        "stock": 90,
        "presentacion": "Caja 1L",
        "categoria": "Lácteos",
        "imagen": "https://images.unsplash.com/photo-1563636619-e9143da7973b?w=300"
    },
    {
        "id": 4,
        "nombre": "Queso Manchego",
        "marca": "Nochebuena",
        "precio": 65,
        "stock": 40,
        "presentacion": "Paquete 400g",
        "categoria": "Lácteos",
        "imagen": "https://images.unsplash.com/photo-1486297678162-eb2a19b0a32d?w=300"
    },
    {
        "id": 5,
        "nombre": "Detergente en polvo",
        "marca": "Ariel",
        "precio": 40,
        "stock": 50,
        "presentacion": "Bolsa 800g",
        "categoria": "Limpieza",
        "imagen": "https://images.unsplash.com/photo-1583947215259-38e31be8751f?w=300"
    },
    {
        "id": 6,
        "nombre": "Cloro Desinfectante",
        "marca": "Cloralex",
        "precio": 28,
        "stock": 80,
        "presentacion": "Botella 1L",
        "categoria": "Limpieza",
        "imagen": "https://images.unsplash.com/photo-1585421514738-01798e348b17?w=300"
    },
    {
        "id": 7,
        "nombre": "Refresco Cola 600ml",
        "marca": "Coca-Cola",
        "precio": 17,
        "stock": 120,
        "presentacion": "Botella 600ml",
        "categoria": "Bebidas",
        "imagen": "https://images.unsplash.com/photo-1629203851122-3726ecdf080e?w=300"
    },
    {
        "id": 8,
        "nombre": "Agua Mineral",
        "marca": "Bonafont",
        "precio": 12,
        "stock": 200,
        "presentacion": "Botella 1L",
        "categoria": "Bebidas",
        "imagen": "https://images.unsplash.com/photo-1548839140-29a749e1cf4d?w=300"
    },
    {
        "id": 9,
        "nombre": "Frijoles Negros",
        "marca": "La Costeña",
        "precio": 22,
        "stock": 100,
        "presentacion": "Lata 560g",
        "categoria": "Enlatados",
        "imagen": "https://images.unsplash.com/photo-1515543904323-de4c2f45e5db?w=300"
    },
    {
        "id": 10,
        "nombre": "Atún en Agua",
        "marca": "Dolores",
        "precio": 28,
        "stock": 75,
        "presentacion": "Lata 295g",
        "categoria": "Enlatados",
        "imagen": "https://images.unsplash.com/photo-1558618666-fcd25c85cd64?w=300"
    },
    {
        "id": 11,
        "nombre": "Papas Fritas",
        "marca": "Sabritas",
        "precio": 18,
        "stock": 150,
        "presentacion": "Bolsa 170g",
        "categoria": "Botanas",
        "imagen": "https://images.unsplash.com/photo-1566478989037-eec170784d0b?w=300"
    },
    {
        "id": 12,
        "nombre": "Cacahuates Japoneses",
        "marca": "De la Rosa",
        "precio": 15,
        "stock": 100,
        "presentacion": "Bolsa 200g",
        "categoria": "Botanas",
        "imagen": "https://images.unsplash.com/photo-1599599810694-b5b37304c041?w=300"
    },
    {
        "id": 13,
        "nombre": "Jitomate Bola",
        "marca": "Del Campo",
        "precio": 35,
        "stock": 60,
        "presentacion": "Caja 1kg",
        "categoria": "Perecederos",
        "imagen": "https://images.unsplash.com/photo-1546470427-227c7369a9b8?w=300"
    },
    {
        "id": 14,
        "nombre": "Cebolla Blanca",
        "marca": "Del Campo",
        "precio": 25,
        "stock": 80,
        "presentacion": "Malla 1kg",
        "categoria": "Perecederos",
        "imagen": "https://images.unsplash.com/photo-1518977956812-cd3dbadaaf31?w=300"
    },
    {
        "id": 15,
        "nombre": "Aceite Vegetal",
        "marca": "Capullo",
        "precio": 45,
        "stock": 70,
        "presentacion": "Botella 1L",
        "categoria": "Abarrotes",
        "imagen": "https://images.unsplash.com/photo-1474979266404-7eaacbcd87c5?w=300"
    },
    {
        "id": 16,
        "nombre": "Sal de Mesa",
        "marca": "La Fina",
        "precio": 12,
        "stock": 150,
        "presentacion": "Bolsa 1kg",
        "categoria": "Abarrotes",
        "imagen": "https://images.unsplash.com/photo-1518110925495-5fe2fda0442c?w=300"
    }
]

categorias = [
    "Todos", "Granos", "Lácteos", "Limpieza", "Bebidas", 
    "Abarrotes", "Perecederos", "Botanas", "Enlatados"
]

carrito = []

@app.route("/")
def index():
    response = send_from_directory('static', 'index.html')
    response.headers['Cache-Control'] = 'no-cache, no-store, must-revalidate'
    return response

@app.route("/productos", methods=["GET"])
def obtener_productos():
    categoria = request.args.get('categoria')
    if categoria and categoria != "Todos":
        productos_filtrados = [p for p in productos if p['categoria'] == categoria]
        return jsonify(productos_filtrados)
    return jsonify(productos)

@app.route("/categorias", methods=["GET"])
def obtener_categorias():
    return jsonify(categorias)

@app.route("/carrito", methods=["GET"])
def obtener_carrito():
    return jsonify(carrito)

@app.route("/carrito", methods=["POST"])
def agregar_carrito():
    data = request.get_json()
    for item in carrito:
        if item['id'] == data['id']:
            item['cantidad'] += data.get('cantidad', 1)
            return jsonify({"mensaje": "Cantidad actualizada", "carrito": carrito})
    carrito.append(data)
    return jsonify({"mensaje": "Producto agregado al carrito", "carrito": carrito})

@app.route("/pedido", methods=["POST"])
def enviar_pedido():
    global carrito
    data = request.get_json()
    folio = f"PED-2025-{len(carrito):03d}"
    carrito = []
    return jsonify({
        "mensaje": "Pedido recibido correctamente",
        "folio": folio,
        "estado": "Pendiente de confirmación",
        "detalle_pedido": data
    })

@app.route("/carrito/<int:indice>", methods=["PUT"])
def actualizar_carrito(indice):
    data = request.get_json()
    if indice < len(carrito):
        carrito[indice] = data
        return jsonify({"mensaje": "Producto actualizado", "carrito": carrito})
    else:
        return jsonify({"error": "Índice no válido"}), 400

@app.route("/carrito/<int:indice>", methods=["DELETE"])
def eliminar_carrito(indice):
    if indice < len(carrito):
        eliminado = carrito.pop(indice)
        return jsonify({
            "mensaje": "Producto eliminado",
            "producto_eliminado": eliminado,
            "carrito": carrito
        })
    else:
        return jsonify({"error": "Índice no válido"}), 400

@app.route("/carrito/vaciar", methods=["DELETE"])
def vaciar_carrito():
    global carrito
    carrito = []
    return jsonify({"mensaje": "Carrito vaciado", "carrito": carrito})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
