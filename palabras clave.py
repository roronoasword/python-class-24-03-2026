def mostrar_info(**kwargs):
    for clave, valor in kwargs.items():
        print(f"{clave}: {valor}")
mostrar_info(nombre="ana", edad =25, ciudad="madrid")