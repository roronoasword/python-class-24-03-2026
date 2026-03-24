a = int(input("ingrese un numero: "))
b = int(input("ingrese un numero: "))
def operaciones(a, b):
    suma = a+b
    resta = a -b
    multiplicacion = a* b
    division = round(a / b,2) if b != 0 else "error"
    return f"la suma es: {suma} \nla resta es: {resta} \nla multipicacion es: {multiplicacion} \nla division es: {division}"

resultados = operaciones(a, b)
print(resultados)
