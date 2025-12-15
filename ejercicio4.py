from geometria import Rectangulo, Triangulo, Circulo

lado = float(input("Ingrese el valor del lado: "))

rectangulo = Rectangulo(lado)
triangulo = Triangulo(lado)
circulo = Circulo(lado)

print("Rectángulo")
print("Área:", rectangulo.area())
print("Perímetro:", rectangulo.perimetro())

print("\nTriángulo")
print("Área:", triangulo.area())
print("Perímetro:", triangulo.perimetro())

print("\nCírculo")
print("Área:", circulo.area())
print("Perímetro:", circulo.perimetro())