
class Libro:
    def __init__(self, titulo, autor, año_publicacion):
        self.titulo = titulo
        self.autor = autor
        self.año_publicacion = año_publicacion
        self.disponible = True  # "disponible" o "prestado"

    def prestar(self):
        if self.disponible:
            self.disponible = False
            print(f"El libro '{self.titulo}' ha sido prestado.")
        else:
            print(f"El libro '{self.titulo}' no está disponible para préstamo.")

    def devolver(self):
        if not self.disponible:
            self.disponible = True
            print(f"El libro '{self.titulo}' ha sido devuelto.")
        else:
            print(f"El libro '{self.titulo}' no estaba prestado.")

class Biblioteca:

    def __init__(self):
        self.libros = []

    def agregar_libro(self, libro):
        self.libros.append(libro)
        print(f"El libro '{libro.titulo}' ha sido agregado a la biblioteca.")

    def mostrar_libros(self):
        if not self.libros:
            print("no hay libros en biblioteca.")
        else:
            print("Libros en biblioteca:")
            for libro in self.libros:
                estado = "Disponible" if libro.disponible else "Prestado"
                print(f"Título: {libro.titulo}, Autor: {libro.autor}, Año: {libro.año_publicacion}, Estado: {estado}")

    def buscar_libro(self, titulo):
        for libro in self.libros:
            if libro.titulo.lower() == titulo.lower():
                estado = "Disponible" if libro.disponible else "Prestado"
                print(f"Libro encontrado: Título: {libro.titulo}, Autor: {libro.autor}, Año: {libro.año_publicacion}, Estado: {estado}")
                return libro
        print(f"No se encontró el libro con título '{titulo}'.")
        return None
    
    def prestar_libro(self, titulo):
        libro = self.buscar_libro(titulo)
        if libro:
            libro.prestar()
            print(f"El libro '{libro.titulo}' ha sido prestado.")
        else:
            print(f"No se puede prestar el libro '{titulo}' porque no está disponible.")

    def devolver_libro(self, titulo):
        libro = self.buscar_libro(titulo)
        if libro:
            libro.devolver()
            print(f"El libro '{libro.titulo}' ha sido devuelto.")
        else:
            print(f"No se puede devolver el libro '{titulo}' porque no está prestado.")

libros = [
    Libro("Python básico", "Guido van Rossum", 2022),
    Libro("Clean Code", "Robert C. Martin", 2008),
    Libro("La Sombra del Viento", "Carlos Ruiz Zafón", 2001),
    Libro("El Principito", "Antoine de Saint-Exupéry", 1943)
]

biblioteca = Biblioteca()
for libro in libros:
    biblioteca.agregar_libro(libro)

print("\n--- Estado inicial de la biblioteca ---\n")
biblioteca.mostrar_libros()
biblioteca.prestar_libro("Python básico \n")
biblioteca.prestar_libro("Python básico \n")  # Intento de prestar un libro ya prestado
biblioteca.buscar_libro("Clean Code \n")
biblioteca.devolver_libro("Python básico \n")
biblioteca.mostrar_libros()


        




