def saludar():
    print("Hola mundo")
saludar()
a = int(input("digite un numero: "))
b = int(input("digite otro numero: "))
#suma
def sumar(a, b):
    resultado = a + b
    return resultado

total = sumar(a, b)
print(f"la suma es: {total}")

#multiplicacion
def multiplicar(a, b):
    resultado = a * b
    return resultado

total = multiplicar(a, b)
print(f"la multiplicacion es: {total}")

#division
def div(a, b):
    resultado = (round(a / b, 2))
    return resultado

total = div(a, b)
print(f"la division es: {total}")

#resta
def resta(a, b):
    resultado = a - b
    return resultado

total = resta(a, b)
print(f"la resta es: {total}")


    