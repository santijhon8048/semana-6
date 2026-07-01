# Clase de servicio Restaurante

class Restaurante:

    def __init__(self):
        self.productos = []

    # Agregar productos
    def agregar_producto(self, producto):
        self.productos.append(producto)

    # Mostrar productos registrados
    def mostrar_productos(self):
        print("\n========== MENÚ DEL RESTAURANTE ==========\n")

        for producto in self.productos:
            producto.mostrar_informacion()