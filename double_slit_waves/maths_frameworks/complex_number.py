import math


class ComplexNumber:
    """
    Custom implementation of complex numbers (z = a + bi) built from scratch
    to support wave superposition and Euler's formula.
    """

    def __init__(self, real: float = 0.0, imag: float = 0.0):
        """
        Initializes a complex number with real and imaginary parts.

        :param real: The real component (a).
        :param imag: The imaginary component (b).
        """
        self.real = float(real)
        self.imag = float(imag)

    def __add__(self, other: "ComplexNumber") -> "ComplexNumber":
        """
        Adds two complex numbers: (a + bi) + (c + di) = (a + c) + (b + d)i.
        Used for the principle of wave superposition.
        """
        if not isinstance(other, ComplexNumber):
            raise TypeError("Operand must be an instance of ComplexNumber.")
        return ComplexNumber(self.real + other.real, self.imag + other.imag)

    def __sub__(self, other: "ComplexNumber") -> "ComplexNumber":
        """
        Subtracts two complex numbers: (a + bi) - (c + di) = (a - c) + (b - d)i.
        """
        if not isinstance(other, ComplexNumber):
            raise TypeError("Operand must be an instance of ComplexNumber.")
        return ComplexNumber(self.real - other.real, self.imag - other.imag)

    def __mul__(self, other: "ComplexNumber | float | int") -> "ComplexNumber":
        """
        Multiplies this complex number by another ComplexNumber or a real scalar.
        (a + bi)(c + di) = (ac - bd) + (ad + bc)i
        """
        if isinstance(other, ComplexNumber):
            real_part = self.real * other.real - self.imag * other.imag
            imag_part = self.real * other.imag + self.imag * other.real
            return ComplexNumber(real_part, imag_part)
        if isinstance(other, (int, float)):
            return ComplexNumber(self.real * other, self.imag * other)
        raise TypeError("Operand must be a ComplexNumber or a numeric scalar.")

    def __truediv__(self, scalar: float | int) -> "ComplexNumber":
        """
        Divides the complex number by a non-zero real scalar (e.g., distance attenuation).
        """
        if not isinstance(scalar, (int, float)):
            raise TypeError("Divisor must be a numeric scalar.")
        if scalar == 0:
            raise ZeroDivisionError("Cannot divide a complex number by zero.")
        return ComplexNumber(self.real / scalar, self.imag / scalar)

    def magnitude(self) -> float:
        """
        Computes the modulus (amplitude) |z| = sqrt(a^2 + b^2).
        """
        return math.sqrt(self.real ** 2 + self.imag ** 2)

    def intensity(self) -> float:
        """
        Computes the wave intensity |z|^2 = a^2 + b^2, proportional to particle
        detection probability on the screen.
        """
        return self.real ** 2 + self.imag ** 2

    def conjugate(self) -> "ComplexNumber":
        """
        Returns the complex conjugate z* = a - bi.
        """
        return ComplexNumber(self.real, -self.imag)

    @classmethod
    def from_euler(cls, amplitude: float, phase: float) -> "ComplexNumber":
        """
        Constructs a complex number using Euler's formula:
        z = A * e^(i * theta) = A * (cos(theta) + i * sin(theta)).

        :param amplitude: Wave amplitude (A).
        :param phase: Wave phase in radians (theta).
        :return: ComplexNumber instance representing the wave state.
        """
        real_part = amplitude * math.cos(phase)
        imag_part = amplitude * math.sin(phase)
        return cls(real_part, imag_part)

    def __eq__(self, other: object) -> bool:
        """
        Checks approximate equality between two complex numbers.
        """
        if not isinstance(other, ComplexNumber):
            return False
        return (
            math.isclose(self.real, other.real, rel_tol=1e-9, abs_tol=1e-9)
            and math.isclose(self.imag, other.imag, rel_tol=1e-9, abs_tol=1e-9)
        )

    def __repr__(self) -> str:
        """
        Returns a readable string representation (e.g., '3.00 + 4.00i').
        """
        sign = "+" if self.imag >= 0 else "-"
        return f"{self.real:.2f} {sign} {abs(self.imag):.2f}i"