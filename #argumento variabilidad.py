#argumento variabilidad
def sumer_todo(*args):
    total = 0
    for numero in args:
        total += numero
    return total
print(sumer_todo(1,2,3))

print(sumer_todo(1,2,3,4,5))