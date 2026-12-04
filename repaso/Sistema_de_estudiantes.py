
class Estudantes:
    def __init__(self, nombre, edad, carrera, calificacion, universidad):
        self.nombre = nombre
        self.edad = edad
        self.carrera = carrera
        self.calificacion = calificacion
        self.universidad = universidad

    def info_estudiante(self):
       print(f"Nombre: {self.nombre}")
       print(f"Edad: {self.edad}")
       print(f"Carrera: {self.carrera}")
       print(f"Calificación: {self.calificacion}")
       print(f"Universidad: {self.universidad}")

    def verificar_aprobacion(self):
        if self.calificacion >= 70:
            print(f"{self.nombre} ha aprobado con una calificación de {self.calificacion}")
        else:
            print(f"{self.nombre} ha reprobado con una calificación de {self.calificacion}")

    def subir_nota(self):
        puntos = int(input(f"Ingrese los puntos a subir para {self.nombre}: "))
        self.calificacion += puntos

        if self.calificacion > 100:
            self.calificacion = 100
        print(f"La calificación de {self.nombre} ha sido actualizada a {self.calificacion}")



estudiante1 = Estudantes("Juan", 20, "Ingeniería", 85, "Universidad Nacional")
estudiante2 = Estudantes("María", 22, "Medicina", 65, "Universidad de los Andes")
estudiante3 = Estudantes("Pedro", 19, "Derecho", 90, "Universidad del Rosario")

estudiante1.info_estudiante()
estudiante1.verificar_aprobacion()
estudiante1.subir_nota()
estudiante1.verificar_aprobacion()

estudiante2.info_estudiante()
estudiante2.verificar_aprobacion()
estudiante2.subir_nota()
estudiante2.verificar_aprobacion()

estudiante3.info_estudiante()
estudiante3.verificar_aprobacion()
estudiante3.subir_nota()
estudiante3.verificar_aprobacion()