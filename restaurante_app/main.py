from modelos.platillo import Platillo 
from modelos.bebida import Bebida 
from servicios.restaurante import Restaurante 

def main():
    mi_restaurante = Restaurante ("Sabor de casa")

    platillo1 = Platillo("Cuy con papas", 15.50, 800)
    platillo2 = Platillo("Encebollado", 3.00, 300, disponible = False)
    bebida1 = Bebida("Coca Cola", 3.75, 3)
    bebida2 = Bebida("Jugo de naranja", 2.60, 1)

    mi_restaurante.agregar_producto(platillo1)
    mi_restaurante.agregar_producto(platillo2)
    mi_restaurante.agregar_producto(bebida1)
    mi_restaurante.agregar_producto(bebida2)

    mi_restaurante.mostrar_menu()

if __name__ == "__main__":
    main()