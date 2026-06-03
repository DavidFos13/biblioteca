from src.libro import Libro
from src.usuario import usuario

class Biblioteca:
    def __init__(self):
        self.libros = []
        self.usuarios = []
        self.logs = []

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

    # --- CRUD USUARIOS ---
    def add_usuario(self, usuario):
        self.usuarios.append(usuario)

    def remove_usuario(self, id_usuario):
        usuario = self.get_usuario(id_usuario)
        if usuario:
            self.usuarios.remove(usuario)
            return True
        return False

    def get_usuario(self, id_usuario):
        for usuario in self.usuarios:
            if usuario.id == id_usuario:
                return usuario
        return None

    def list_usuarios(self):
        return self.usuarios

    def habilita_usuario(self, id_usuario):
        u = self.get_usuario(id_usuario)
        if u: u.habilitado = True

    def deshabilita_usuario(self, id_usuario):
        u = self.get_usuario(id_usuario)
        if u: u.habilitado = False

    def buscar_usuario_por_nombre(self, nombre):
        return [u for u in self.usuarios if nombre.lower() in u.nombre.lower()]

    def prestar_libro(self, libro_id, usuario_id):
        libro = self.get_libro(libro_id)
        usuario = self.get_usuario(usuario_id)
        if not libro or not usuario:
            return False
        if not libro.disponible or not usuario.habilitado:
            return False
        libro.disponible = False
        self.logs.append(f"Usuario {usuario.nombre} ha prestado Libro {libro.titulo}")
        return True

    def devolver_libro(self, libro_id, usuario_id):
        libro = self.get_libro(libro_id)
        usuario = self.get_usuario(usuario_id)
        if not libro or not usuario:
            return False
        libro.disponible = True
        self.logs.append(f"Usuario {usuario.nombre} ha devuelto Libro {libro.titulo}")
        return True

    def operar(self, accion, datos):
        if accion == "prestar":
            return self.prestar_libro(datos.get("libro_id"), datos.get("usuario_id"))
        elif accion == "devolver":
            return self.devolver_libro(datos.get("libro_id"), datos.get("usuario_id"))
        return False
    