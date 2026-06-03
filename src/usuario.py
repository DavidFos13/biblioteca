class usuario:
    def __init__(self, id, nombre, apellidos, email, habilitado=True):
        self.id = id
        self.nombre = nombre
        self.apellidos = apellidos
        self.email = email
        self.habilitado = habilitado