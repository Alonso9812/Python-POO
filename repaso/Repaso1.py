
class Persona:
    def __init__(self, nombre, edad, carrera, hobies):
        self.nombre = nombre
        self.edad = edad
        self.carrera = carrera
        self.hobies = hobies

    def datos(self):
        print(f"Nombre: {self.nombre}")
        print(f"Edad: {self.edad}")
        print(f"Carrera: {self.carrera}")
        print(f"Hobies: {self.hobies}")

persona1 = Persona("Jordi", 28, "Ingenieria de sistemas", ["Futbol", "Videojuegos", "Ajedrez"])
persona1.datos()


class Trabajador(Persona):
    def __init__(self, nombre, edad, carrera, hobies, empresa, puesto, salario):
        super().__init__(nombre, edad, carrera, hobies)
        self.empresa = empresa
        self.puesto = puesto
        self.salario = salario

    def datos_trabajador(self): 
        print(f"Empresa: {self.empresa}")
        print(f"Puesto: {self.puesto}")
        print(f"Salario: {self.salario}")

    def salario_neto(self, seguro = 100000):
        salario_neto = self.salario - seguro
        print(f"Salario Neto: {salario_neto}")


trabajador1 = Trabajador("Jordi", 28, "Ingenieria de sistemas", ["Futbol", "Videojuegos", "Ajedrez"], "Google", "Desarrollador", 2500000)
trabajador1.datos_trabajador()
trabajador1.salario_neto()