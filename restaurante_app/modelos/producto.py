# Clase padre Producto

class Producto:

    def __init__(self, nombre, precio, disponible=True):
        self.nombre = nombre
        self.__precio = precio   # Encapsulación
        self.disponible = disponible

    # Getter
    def obtener_precio(self):
        return self.__precio

    # Setter con validación
    def cambiar_precio(self, nuevo_precio):
        if nuevo_precio > 0:
            self.__precio = nuevo_precio
        else:
            print("Error: El precio debe ser mayor que cero.")

    def mostrar_informacion(self):
        estado = "Disponible" if self.disponible else "No disponible"

        print(f"""
Producto: {self.nombre}
Precio: ${self.__precio:.2f}
Estado: {estado}
""")