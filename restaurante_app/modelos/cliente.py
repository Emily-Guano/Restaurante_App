# Archivo: modelos/cliente.py
# Esta clase representa un cliente del restaurante

class Cliente:
    def __init__(self, nombre, mesa):
        # Constructor: guarda los datos del cliente
        self.nombre = nombre
        self.mesa = mesa

    def __str__(self):
        # Devuelve el cliente en forma de texto bonito
        return f"Cliente: {self.nombre} - Mesa: {self.mesa}"
