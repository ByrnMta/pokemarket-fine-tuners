import unittest
from calculador import calcular

class TestCalculador(unittest.TestCase):
	def test_sumar(self):
		self.assertEqual(calcular('sumar', 2, 3), 5)
		self.assertEqual(calcular('sumar', -1, 1), 0)

	def test_restar(self):
		self.assertEqual(calcular('restar', 5, 3), 2)
		self.assertEqual(calcular('restar', 0, 1), -1)

	def test_multiplicar(self):
		self.assertEqual(calcular('multiplicar', 2, 3), 6)
		self.assertEqual(calcular('multiplicar', -2, 3), -6)

	def test_operacion_invalida(self):
		with self.assertRaises(ValueError):
			calcular('dividir', 2, 2)

if __name__ == '__main__':
	unittest.main()
