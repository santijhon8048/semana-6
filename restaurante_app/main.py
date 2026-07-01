from modelos.platillo import Platillo
from modelos.bebida import Bebida
from servicios.restaurante import Restaurante


def main():

    restaurante = Restaurante()

    # Objetos Platillo
    platillo1 = Platillo(
        "Arroz con Pollo",
        8.50,
        650
    )

    platillo2 = Platillo(
        "Lasaña",
        10.00,
        820
    )

    # Objetos Bebida
    bebida1 = Bebida(
        "Jugo Natural",
        2.50,
        400
    )

    bebida2 = Bebida(
        "Gaseosa",
        1.75,
        500
    )

    # Cambio de precio válido
    bebida2.cambiar_precio(2.00)

    # Cambio inválido
    platillo2.cambiar_precio(-5)

    # Agregar productos
    restaurante.agregar_producto(platillo1)
    restaurante.agregar_producto(platillo2)
    restaurante.agregar_producto(bebida1)
    restaurante.agregar_producto(bebida2)

    # Mostrar menú
    restaurante.mostrar_productos()


if __name__ == "__main__":
    main()