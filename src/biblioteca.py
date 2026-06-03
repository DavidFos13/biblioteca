from src.usuario import usuario
class Biblioteca:
    def __init__(self):
        self.libros = []
        self.usuarios = []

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