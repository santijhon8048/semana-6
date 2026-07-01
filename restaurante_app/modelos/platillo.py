from modelos.producto import Producto

# Clase hija Platillo

class Platillo(Producto):

    def __init__(self, nombre, precio, calorias, disponible=True):
        super().__init__(nombre, precio, disponible)
        self.calorias = calorias

    # Polimorfismo
    def mostrar_informacion(self):
        estado = "Disponible" if self.disponible else "No disponible"

        print(f"""
------ PLATILLO ------
Nombre: {self.nombre}
Precio: ${self.obtener_precio():.2f}
Calorías: {self.calorias} kcal
Estado: {estado}
""")