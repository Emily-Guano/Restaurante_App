# Archivo: main.py
# Este es el archivo principal, aqui se unen todas las clases

from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

# Crear el restaurante
mi_restaurante = Restaurante("El Buen Sabor")

# Crear 3 productos
producto1 = Producto("Ceviche", 8.50, "Plato")
producto2 = Producto("Arroz con Pollo", 6.00, "Plato")
producto3 = Producto("Jugo de Naranja", 2.50, "Bebida")

# Agregar los productos al restaurante
mi_restaurante.agregar_producto(producto1)
mi_restaurante.agregar_producto(producto2)
mi_restaurante.agregar_producto(producto3)

# Crear 2 clientes
cliente1 = Cliente("Maria", 1)
cliente2 = Cliente("Carlos", 2)

# Agregar los clientes al restaurante
mi_restaurante.agregar_cliente(cliente1)
mi_restaurante.agregar_cliente(cliente2)

# Mostrar todo ordenado
print(mi_restaurante)
mi_restaurante.mostrar_productos()
mi_restaurante.mostrar_clientes()
