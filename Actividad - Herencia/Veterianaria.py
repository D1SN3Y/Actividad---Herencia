class Animal:
    
    def __init__(self, nombre, especie):
        self.nombre = nombre
        self.especie = especie

    def mostrar_animal(self):
        print("Nombre:", self.nombre)
        print("Especie:", self.especie)


class Perro(Animal):
    
    def __init__(self, nombre, especie, raza):
        super().__init__(nombre, especie) 
        self.raza = raza

    def mostrar_raza(self):
        print("Raza:", self.raza)


nombre = input("Ingrese el nombre del animal: ")
especie = input("Ingrese la especie: ")
raza = input("Ingrese la raza del perro: ")

perro1 = Perro(nombre, especie, raza)

print("\n--- Datos del animal ---")
perro1.mostrar_animal()

print("\n--- Datos del perro ---")
perro1.mostrar_raza()