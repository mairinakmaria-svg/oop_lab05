from __future__ import annotations
from math import gcd


class Rational:
    """Клас для роботи з раціональними числами виду n/d."""

    def __init__(self, numerator=0, denominator=None):
        """
        Конструктор може приймати:
        1) два цілі числа: Rational(3, 4)
        2) один цілий аргумент: Rational(5)
        3) рядок у вигляді дробу або числа: Rational("3/4"), Rational("-7")
        4) інший Rational: Rational(existing_rational)
        """

        if isinstance(numerator, Rational) and denominator is None:
            self.n = numerator.n
            self.d = numerator.d
            return

        if denominator is None:
            if isinstance(numerator, str):
                value = numerator.strip()
                if "/" in value:
                    parts = value.split("/")
                    if len(parts) != 2:
                        raise ValueError(f"Неправильний формат дробу: {value}")
                    numerator = int(parts[0])
                    denominator = int(parts[1])
                else:
                    numerator = int(value)
                    denominator = 1
            else:
                numerator = int(numerator)
                denominator = 1
        else:
            numerator = int(numerator)
            denominator = int(denominator)

        if denominator == 0:
            raise ZeroDivisionError("Знаменник не може дорівнювати нулю")

        self.n = numerator
        self.d = denominator
        self._reduce()

    def _reduce(self):
        """Скорочення дробу і перенесення мінуса в чисельник."""
        if self.d < 0:
            self.n = -self.n
            self.d = -self.d

        common_divisor = gcd(abs(self.n), abs(self.d))
        self.n //= common_divisor
        self.d //= common_divisor

    @staticmethod
    def _to_rational(value):
        """Перетворює int, str або Rational у Rational."""
        if isinstance(value, Rational):
            return value
        return Rational(value)

    def __add__(self, other):
        other = Rational._to_rational(other)
        return Rational(self.n * other.d + other.n * self.d, self.d * other.d)

    def __radd__(self, other):
        return self.__add__(other)

    def __sub__(self, other):
        other = Rational._to_rational(other)
        return Rational(self.n * other.d - other.n * self.d, self.d * other.d)

    def __rsub__(self, other):
        other = Rational._to_rational(other)
        return other.__sub__(self)

    def __mul__(self, other):
        other = Rational._to_rational(other)
        return Rational(self.n * other.n, self.d * other.d)

    def __rmul__(self, other):
        return self.__mul__(other)

    def __truediv__(self, other):
        other = Rational._to_rational(other)
        if other.n == 0:
            raise ZeroDivisionError("Ділення на нуль неможливе")
        return Rational(self.n * other.d, self.d * other.n)

    def __rtruediv__(self, other):
        other = Rational._to_rational(other)
        return other.__truediv__(self)

    def __float__(self):
        return self.n / self.d

    def __str__(self):
        if self.d == 1:
            return str(self.n)
        return f"{self.n}/{self.d}"

    def __repr__(self):
        return f"Rational({self.n}, {self.d})"
