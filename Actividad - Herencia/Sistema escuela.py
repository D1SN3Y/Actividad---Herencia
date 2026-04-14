class Persona:
    
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    def imprimir_persona(self):
        print("Nombre:", self.nombre)
        print("Edad:", self.edad)


class Estudiante(Persona):
    
    def __init__(self, nombre, edad, grado):
        super().__init__(nombre, edad) 
        self.grado = grado

    def imprimir_estudiante(self):
        print("Grado:", self.grado)

nombre = input("Ingrese el nombre: ")
edad = int(input("Ingrese la edad: "))
grado = input("Ingrese el grado: ")

est = Estudiante(nombre, edad, grado)


print("\n--- Datos de la persona ---")
est.imprimir_persona()

print("\n--- Datos del estudiante ---")
est.imprimir_estudiante()