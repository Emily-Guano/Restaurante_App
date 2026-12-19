# Archivo: servicios/restaurante.py
# Esta clase coordina los productos y los clientes del restaurante

class Restaurante:
    def __init__(self, nombre):
        # Constructor: guarda el nombre y crea 2 listas vacias
        self.nombre = nombre
        self.productos = []
        self.clientes = []

    def agregar_producto(self, producto):
        # Agrega un producto a la lista de productos
        self.productos.append(producto)

    def agregar_cliente(self, cliente):
        # Agrega un cliente a la lista de clientes
        self.clientes.append(cliente)

    def mostrar_productos(self):
        # Muestra todos los productos del restaurante
        print("--- Productos ---")
        for producto in self.productos:
            print(producto)

    def mostrar_clientes(self):
        # Muestra todos los clientes del restaurante
        print("--- Clientes ---")
        for cliente in self.clientes:
            print(cliente)

    def __str__(self):
        # Devuelve el nombre del restaurante en forma de texto
        return f"Restaurante: {self.nombre}"
