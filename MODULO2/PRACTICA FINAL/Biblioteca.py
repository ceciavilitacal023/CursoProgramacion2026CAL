
# Multa por dia en retrasos

MULTA_POR_DIA = 0.5

def multa(dias_atrasados, multa_dia=MULTA_POR_DIA):
    """Cantidad de Bs extras por pagar, depediendo de la cantidad de dias de retraso"""
    if dias_atrasados<=0:
        return 0
    else: 
        return dias_atrasados*multa_dia

print(multa(10))

# Listas
libros = ["Python basico", "C++ desde cero", "Algoritmos"]
#
libros.append("Redes")
print(libros[0])
print(libros[-1])
print(len(libros))

for titulo in libros:
    print(titulo)


libros = [{"titulo": "Redes", "disponible": True},
          {"titulo": "Linux", "disponible": True}]


opc = ""
while opc != 0:
    opc = int(input("Elija una opcion: 1. ver 2. prestar 0.salir "))

    if opc == 1:
        for lib in libros:
            print(lib["titulo"], lib["disponible"])

    if opc == 2:
        buscado = input("Introduce el nombre del libro")
        for libr in libros:
            if buscado == libr["titulo"]:
                print("Libro encontrado")
                if libr["disponible"] == True:
                    print("Esta disponible")
                    libr["disponible"] = False
                    print("Ahora se lo estamos prestando")
                else:
                    print("El libro no esta disponible")




