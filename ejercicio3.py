expresion = input("Ingrese su operación: ")

expresion = expresion.strip().split()

if len(expresion) != 3:
    print("Error: Formato inválido. Use: numero operador numero")
    exit()

numero1 = expresion[0]
numero2 = expresion[2]
operador = expresion[1]

def convertir_float(numero1, numero2):
    try:
        return float(numero1), float(numero2)          
    except ValueError:
        print("Error: Debe ingresar números válidos.")

class Verificar(Exception):
    def __init__(self, operador):
        super().__init__(f"Operador inválido: {operador}. Use +, -, * o /")
        self.operador = operador
        
    def verificar_operador(operador):
        operadores_validos = {"+", "-", "*", "/"}
        
        if operador not in operadores_validos:
            raise Verificar(operador)
        
try:
    Verificar.verificar_operador(operador)

    numero1, numero2 = convertir_float(numero1, numero2)

    if operador == "+":
        resultado = numero1 + numero2
    elif operador == "-":
        resultado = numero1 - numero2
    elif operador == "*":
        resultado = numero1 * numero2
    elif operador == "/":
        if numero2 == 0:
            print("Error: No se puede dividir entre cero.")
            exit()
        resultado = numero1 / numero2

    print("Resultado:", resultado)

except Verificar as e:
    print(e)

except ValueError as e:
    print(e)