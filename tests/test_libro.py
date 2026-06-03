import unittest
from src.libro import Libro

class TestLibroBase(unittest.TestCase):
    def test_crear_libro_atributos(self):
        libro = Libro(1, "1984", "George Orwell", "978-0451524935")
        self.assertEqual(libro.titulo, "1984")
        self.assertTrue(libro.disponible)

if __name__ == "__main__":
    unittest.main()
