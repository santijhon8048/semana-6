from modelos.producto import Producto

# Clase hija Bebida

class Bebida(Producto):

    def __init__(self, nombre, precio, volumen_ml, disponible=True):
        super().__init__(nombre, precio, disponible)
        self.volumen_ml = volumen_ml

    # Polimorfismo
    def mostrar_informacion(self):
        estado = "Disponible" if self.disponible else "No disponible"

        print(f"""
------ BEBIDA ------
Nombre: {self.nombre}
Precio: ${self.obtener_precio():.2f}
Volumen: {self.volumen_ml} ml
Estado: {estado}
""")