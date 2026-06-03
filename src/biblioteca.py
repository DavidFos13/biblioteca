from src.libro import Libro
class Biblioteca:
    def __init__(self):
        self.libros = []
        self.usuarios = []

    def add_libro(self, libro):
        self.libros.append(libro)

    def remove_libro(self, id_libro):
        libro = self.get_libro(id_libro)
        if libro:
            self.libros.remove(libro)
            return True
        return False

    def get_libro(self, id_libro):
        for libro in self.libros:
            if libro.id == id_libro:
                return libro
        return None

    def list_libros(self):
        return self.libros

    def buscar_por_titulo(self, titulo):
        return [l for l in self.libros if titulo.lower() in l.titulo.lower()]

    def buscar_por_autor(self, autor):
        return [l for l in self.libros if autor.lower() in l.autor.lower()]

    def buscar_disponibles(self):
        return [l for l in self.libros if l.disponible]