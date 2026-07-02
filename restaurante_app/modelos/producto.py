class Producto:
    def __init__ (self, nombre: str, precio: float, disponible: bool = True):
            self.nombre = nombre 
            self.__precio = precio
            self.disponible = disponible 

    def obtener_precio (self):
          return self.__precio
    
    def cambiar_precio (self, nuevo_precio: float):
          if nuevo_precio >0:
                self.__precio = nuevo_precio 
          else:
                print (f"Error: el precio de '{self.nombre}' debe ser mayor a 0")
    
    def mostrar_informacion (self):
          return  f"Producto: {self.nombre}, Precio: $ {self.__precio: .2f}"
            