import math

class Figura:
    def __init__(self, lado):
        self.lado = lado

    def area(self):
        pass

    def perimetro(self):
        pass


class Rectangulo(Figura):
    def area(self):
        return self.lado * self.lado

    def perimetro(self):
        return self.lado * 4


class Triangulo(Figura):
    def area(self):
        return (self.lado * self.lado) / 2

    def perimetro(self):
        return self.lado * 3


class Circulo(Figura):
    def area(self):
        return math.pi * self.lado ** 2

    def perimetro(self):
        return 2 * math.pi * self.lado