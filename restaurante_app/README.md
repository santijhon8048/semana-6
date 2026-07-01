Restaurante App
Autor

Nombre del estudiante: Cesar Joel Santi Guatatuca

Asignatura: Programación Orientada a Objetos

Año: 2026

Descripción

Restaurante App es una aplicación desarrollada en Python utilizando Programación Orientada a Objetos (POO). El sistema administra los productos de un restaurante mediante una relación de herencia entre una clase general y dos clases especializadas.

Objetivo

Aplicar los principales conceptos de Programación Orientada a Objetos, entre ellos:

Clases y objetos.
Herencia.
Encapsulación.
Polimorfismo.
Modularización del código.
Reutilización de código mediante super().
Estructura del proyecto
restaurante_app/
│
├── modelos/
│   ├── __init__.py
│   ├── producto.py
│   ├── platillo.py
│   └── bebida.py
│
├── servicios/
│   ├── __init__.py
│   └── restaurante.py
│
├── main.py
└── README.md
Clases implementadas
Producto

Clase padre que representa un producto general del restaurante.

Atributos:

nombre
precio (encapsulado)
disponible

Métodos:

obtener_precio()
cambiar_precio()
mostrar_informacion()
Platillo

Clase hija que hereda de Producto.

Atributo adicional:

calorías

Sobrescribe el método mostrar_informacion() para mostrar información específica de los platillos.

Bebida

Clase hija que hereda de Producto.

Atributo adicional:

volumen en mililitros

Sobrescribe el método mostrar_informacion() para mostrar información específica de las bebidas.

Restaurante

Clase encargada de administrar una lista de productos.

Métodos principales:

agregar_producto()
mostrar_productos()
Conceptos de Programación Orientada a Objetos aplicados
Herencia.
Encapsulación mediante el atributo privado __precio.
Polimorfismo al sobrescribir mostrar_informacion().
Constructores (__init__()).
Uso de super() para reutilizar el constructor de la clase padre.
Métodos de acceso (getter) y modificación (setter).
Validación del precio para impedir valores menores o iguales a cero.
Organización modular del proyecto.
Ejecución del programa

Desde la carpeta principal del proyecto, ejecutar el siguiente comando:

python main.py
Resultado esperado

El programa registra dos platillos y dos bebidas, los almacena en una lista dentro de la clase Restaurante y muestra la información de cada producto en la consola, evidenciando el uso de la herencia, la encapsulación y el polimorfismo.

Conclusión

Este proyecto permitió aplicar los fundamentos de la Programación Orientada a Objetos en Python mediante el desarrollo de un sistema para administrar productos de un restaurante. La implementación de herencia, encapsulación y polimorfismo favorece la reutilización del código, mejora su organización y facilita el mantenimiento y la ampliación del sistema.