# Archivo: modelos/producto.py
# Esta clase representa un producto del restaurante (plato o bebida)

class Producto:
    def __init__(self, nombre, precio, tipo):
        # Constructor: guarda los datos del producto
        self.nombre = nombre
        self.precio = precio
        self.tipo = tipo

    def __str__(self):
        # Devuelve el producto en forma de texto bonito
        return f"{self.nombre} - ${self.precio} ({self.tipo})"
