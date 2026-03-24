#tabla

entrada = input(("ingrese un valor a la tabla, si el valor no es ingresado se tomara el 5: "))

if entrada == "":
    c = 5
else:
    c = int(entrada)

def tabla(c):
    for i in range(1, 11):
        print(f"{c} x {i} = {c * i}")
tabla(c)