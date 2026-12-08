import math
import unittest
from maths_frameworks.complex_number import ComplexNumber


class TestComplexNumber(unittest.TestCase):
    """
    Unit test suite for the custom ComplexNumber class, verifying arithmetic
    operations, Euler's formula, properties, and error handling.
    """

    def test_initialization(self):
        """Tests default and custom initialization of real and imaginary parts."""
        z_default = ComplexNumber()
        self.assertEqual(z_default.real, 0.0)
        self.assertEqual(z_default.imag, 0.0)

        z_custom = ComplexNumber(3, -4)
        self.assertEqual(z_custom.real, 3.0)
        self.assertEqual(z_custom.imag, -4.0)

    def test_addition(self):
        """Tests addition of two complex numbers and invalid operand handling."""
        z1 = ComplexNumber(2, 3)
        z2 = ComplexNumber(1, -4)
        self.assertEqual(z1 + z2, ComplexNumber(3, -1))

        with self.assertRaises(TypeError):
            _ = z1 + 5

    def test_subtraction(self):
        """Tests subtraction of two complex numbers and invalid operand handling."""
        z1 = ComplexNumber(5, 2)
        z2 = ComplexNumber(3, 4)
        self.assertEqual(z1 - z2, ComplexNumber(2, -2))

        with self.assertRaises(TypeError):
            _ = z1 - "invalid"

    def test_multiplication(self):
        """Tests multiplication with another ComplexNumber, scalars, and invalid types."""
        z1 = ComplexNumber(2, 3)
        z2 = ComplexNumber(4, -5)
        self.assertEqual(z1 * z2, ComplexNumber(23, 2))
        self.assertEqual(z1 * 2, ComplexNumber(4, 6))
        self.assertEqual(z1 * 0.5, ComplexNumber(1.0, 1.5))

        with self.assertRaises(TypeError):
            _ = z1 * "invalid"

    def test_division(self):
        """Tests scalar division, zero-division protection, and invalid divisor types."""
        z = ComplexNumber(4, -6)
        self.assertEqual(z / 2, ComplexNumber(2, -3))

        with self.assertRaises(ZeroDivisionError):
            _ = z / 0

        with self.assertRaises(TypeError):
            _ = z / "invalid"

    def test_magnitude_and_intensity(self):
        """Tests modulus |z| and wave intensity |z|^2 calculations."""
        z = ComplexNumber(3, 4)
        self.assertAlmostEqual(z.magnitude(), 5.0)
        self.assertAlmostEqual(z.intensity(), 25.0)

    def test_conjugate(self):
        """Tests complex conjugate z* = a - bi."""
        z = ComplexNumber(3, 4)
        self.assertEqual(z.conjugate(), ComplexNumber(3, -4))

    def test_from_euler(self):
        """Tests Euler's formula A * e^(i * theta) at key angles."""
        self.assertEqual(ComplexNumber.from_euler(1.0, 0.0), ComplexNumber(1.0, 0.0))
        self.assertEqual(ComplexNumber.from_euler(2.0, math.pi / 2), ComplexNumber(0.0, 2.0))
        self.assertEqual(ComplexNumber.from_euler(1.0, math.pi), ComplexNumber(-1.0, 0.0))

    def test_equality_and_repr(self):
        """Tests equality comparison and string formatting."""
        self.assertEqual(ComplexNumber(1, 2), ComplexNumber(1, 2))
        self.assertNotEqual(ComplexNumber(1, 2), ComplexNumber(1, 3))
        self.assertNotEqual(ComplexNumber(1, 2), "not_a_complex_number")

        self.assertEqual(repr(ComplexNumber(3, 4)), "3.00 + 4.00i")
        self.assertEqual(repr(ComplexNumber(3, -4)), "3.00 - 4.00i")


if __name__ == "__main__":
    unittest.main()