from .producto import Producto

class Bebida(Producto):
    def __init__ (self, nombre: str, precio: float, litros: int, disponible: bool = True):
        super() .__init__(nombre, precio, disponible)
        self.litros = litros 

    def mostrar_informacion(self):
        return (f"Bebida: {self.nombre}, Precio: ${self.obtener_precio(): .2f}, Litros: {self.litros}, {'Disponible' if self.disponible else 'No disponible'}")