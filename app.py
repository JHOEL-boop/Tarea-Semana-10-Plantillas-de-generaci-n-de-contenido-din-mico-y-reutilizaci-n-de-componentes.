from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def index():
    # Ya no retorna texto plano
    return render_template("index.html", titulo="Inicio")

@app.route("/about")
def about():
    return render_template("about.html", titulo="Acerca de")

# Rutas relacionadas al proyecto (ejemplos)
@app.route("/productos")
def productos():
    lista_productos = [
        {"nombre": "Producto A", "precio": 10.50, "stock": 12},
        {"nombre": "Producto B", "precio": 5.00, "stock": 20},
        {"nombre": "Producto C", "precio": 15.99, "stock": 7},
    ]
    return render_template("productos.html", titulo="Productos", productos=lista_productos)

@app.route("/clientes")
def clientes():
    lista_clientes = [
        {"nombre": "Ana", "ciudad": "Quito"},
        {"nombre": "Carlos", "ciudad": "Manta"},
        {"nombre": "María", "ciudad": "Portoviejo"},
    ]
    return render_template("clientes.html", titulo="Clientes", clientes=lista_clientes)

@app.route("/factura")
def factura():
    factura = {
        "numero": "F-001",
        "cliente": "Ana",
        "items": [
            {"producto": "Producto A", "cantidad": 2, "precio": 10.50},
            {"producto": "Producto B", "cantidad": 1, "precio": 5.00},
        ],
    }
    total = sum(i["cantidad"] * i["precio"] for i in factura["items"])
    return render_template("factura.html", titulo="Factura", factura=factura, total=total)

if __name__ == "__main__":
    app.run(debug=True)