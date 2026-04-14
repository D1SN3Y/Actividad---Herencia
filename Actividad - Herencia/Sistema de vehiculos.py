class Vehiculo:
    
    def __init__(self, marca, anio):
        self.marca = marca
        self.anio = anio

    def mostrar_vehiculo(self):
        print("Marca:", self.marca)
        print("Año:", self.anio)


class Coche(Vehiculo):
    
    def __init__(self, marca, anio, modelo):
        super().__init__(marca, anio)  
        self.modelo = modelo

    def mostrar_modelo(self):
        print("Modelo:", self.modelo)


marca = input("Ingrese la marca: ")
anio = int(input("Ingrese el año: "))
modelo = input("Ingrese el modelo: ")

auto1 = Coche(marca, anio, modelo)

print("\n--- Datos del vehículo ---")
auto1.mostrar_vehiculo()

print("\n--- Datos del coche ---")
auto1.mostrar_modelo()