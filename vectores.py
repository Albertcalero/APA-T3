"""
Albert Calero Alvarez

"""

import unittest


class Vector:
    def __init__(self, datos):
        self.datos = list(datos)

    def __repr__(self):
        return f"Vector({self.datos})"

    def __eq__(self, other):
        return self.datos == other.datos

    def __add__(self, other):
        return Vector([a + b for a, b in zip(self.datos, other.datos)])

    # MULTIPLICACIÓN (*)
    def __mul__(self, other):
        # Escalar
        if isinstance(other, (int, float)):
            return Vector([a * other for a in self.datos])

        # Hadamard
        if isinstance(other, Vector):
            return Vector([a * b for a, b in zip(self.datos, other.datos)])

        return NotImplemented

    def __rmul__(self, other):
        return self.__mul__(other)

    # PRODUCTO ESCALAR (@)
    def __matmul__(self, other):
        return sum(a * b for a, b in zip(self.datos, other.datos))

    # COMPONENTE PARALELA (//)
    def __floordiv__(self, other):
        dot = self @ other
        norm_sq = other @ other
        factor = dot / norm_sq
        return other * factor

    # COMPONENTE PERPENDICULAR (%)
    def __mod__(self, other):
        return self - (self // other)

    def __sub__(self, other):
        return Vector([a - b for a, b in zip(self.datos, other.datos)])


# TESTS UNITARIOS

class TestVector(unittest.TestCase):

    def test_multiplicacion(self):
        v1 = Vector([1, 2, 3])
        v2 = Vector([4, 5, 6])

        self.assertEqual(v1 * 2, Vector([2, 4, 6]))
        self.assertEqual(v1 * v2, Vector([4, 10, 18]))

    def test_producto_escalar(self):
        v1 = Vector([1, 2, 3])
        v2 = Vector([4, 5, 6])

        self.assertEqual(v1 @ v2, 32)

    def test_descomposicion(self):
        v1 = Vector([2, 1, 2])
        v2 = Vector([0.5, 1, 0.5])

        self.assertEqual(v1 // v2, Vector([1.0, 2.0, 1.0]))
        self.assertEqual(v1 % v2, Vector([1.0, -1.0, 1.0]))


if __name__ == "__main__":
    unittest.main(verbosity=2)