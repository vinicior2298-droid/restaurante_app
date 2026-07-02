# Restaurante APP 

# Autor: Richard Vinicio Morocho Torres 

# Descripción del código 

Este proyecto implementa un sistema de gestión de productos de un restaurante utilizando POO en Python. En este sentido, el sistema permite registrar platillos y bebidas, administrarlos en un menú y mostrar su información aplicando principios de "Herencia, Encapsulación y Polimorfismo"

# Estrutura del proyecto

El presente proyecto mantiene la siguiente estructura:

restaurante_app/
|---modelos/
| |----init.py 
| |----producto.py        #clase padre producto 
| |----platillo.py        #clase hija platillo 
| |----bebida.py          #clase hija bebida
|---servicios/
| |----init.py
| |----restaurante.py     #clase servicio restaurante 
|---main.py               #punto de arranque del programa 

-modelos: contiene la clase que representan los productos.
-servicios: contiene la clase que administra el restaurante.
-main.py: crea objetos, los agrega al restaurante y muestra el menú. 

# Relación de herencia 

-Producto: clase padre con atributos tales como nombre, precio y disponible.
-Platillo: clase hija que añade el atributo calorías.
-Bebida: clase hija que añade el atributo litros.

# Atributo de encapsulación 

En la clase producto, el atributo "__precio" esta protegido mediante encapsulación.
Se accede y modifica através de los métodos: 
- "obtener_precio ()"
- "cambiar precio ()"     #con validación para que el precio sea mayor a 0

# Polimorfismo 

El método "mostrar_información ()" se sobrescribe en las clases hijas:
- En platillo, se muestra nombre, precio y calorías.
- En bebida, muestra nombre, precio y litros. 

Al recorrer la lista de productos en la "clase restaurante", se ejecuta "mostrar_información ()" de forma polimórfica según el tipo de objeto. 

# Reflexión 

La aplicación de principios de POO en proyectos modulares de Python permite:  
- Organizar el código de manera clara y escalable.  
- Reutilizar atributos y métodos mediante herencia.  
- Proteger datos sensibles con encapsulación.  
- Adaptar comportamientos con polimorfismo, logrando flexibilidad.  

Estos principios son fundamentales para desarrollar sistemas mantenibles, reutilizables y fáciles de extender en contextos reales como la gestión de un restaurante.