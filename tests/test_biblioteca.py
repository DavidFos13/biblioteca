import unittest
from src.libro import Libro
from src.usuario import usuario
from src.biblioteca import Biblioteca

class TestBibliotecaSistema(unittest.TestCase):
    def setUp(self):
        self.biblioteca = Biblioteca()
        self.libro = Libro(1, "Los Futbolisimos", "Roberto Santiago", "111-111-111")
        self.usuario = usuario(1, "David", "Fos", "dfos@launion.es")
        self.biblioteca.add_libro(self.libro)
        self.biblioteca.add_usuario(self.usuario)

    def test_crud_alta_y_baja_libro(self):
        nuevo = Libro(2, "El diario de Greg", "Jeff Kinney", "222-222-222")
        self.biblioteca.add_libro(nuevo)
        self.assertEqual(len(self.biblioteca.list_libros()), 2)
        self.biblioteca.remove_libro(2)
        self.assertEqual(len(self.biblioteca.list_libros()), 1)

    def test_busqueda_libro_coincidencia_parcial(self):
        resultados = self.biblioteca.buscar_por_titulo("Futbolisimos")
        self.assertEqual(len(resultados), 1)

    def test_busqueda_usuario_coincidencia_parcial(self):
        resultados = self.biblioteca.buscar_usuario_por_nombre("david")
        self.assertEqual(len(resultados), 1)

if __name__ == "__main__":
    unittest.main()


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


    def test_error_prestamo_libro_no_disponible(self):
        self.biblioteca.prestar_libro(1, 1)
        resultado = self.biblioteca.prestar_libro(1, 1)
        self.assertFalse(resultado)


    def test_error_prestamo_usuario_deshabilitado(self):
        self.biblioteca.deshabilita_usuario(1)
        resultado = self.biblioteca.prestar_libro(1, 1)
        self.assertFalse(resultado)


    def test_registro_de_logs_operacionales(self):
        self.biblioteca.prestar_libro(1, 1)
        self.assertEqual(len(self.biblioteca.logs), 1)
        self.assertIn("ha prestado Libro", self.biblioteca.logs[0])