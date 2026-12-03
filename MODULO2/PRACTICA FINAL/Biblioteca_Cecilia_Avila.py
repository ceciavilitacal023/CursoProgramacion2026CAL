"""
Proyecto final del Modulo 2 - Terminar la biblioteca
Autor: Cecilia Avila
Biblioteca con libros fisicos y digitales.
El usuario puede consultar, prestar y devolver libros
seleccionandolos por numero.
"""

# ---------------------------------------------------------------
# Constantes
# ---------------------------------------------------------------
MULTA_POR_DIA = 0.5
DIAS_NORMAL = 7
DIAS_DIGITAL = 14


# ---------------------------------------------------------------
# Funcion para calcular multas
# ---------------------------------------------------------------
def multa(dias_atraso, por_dia=MULTA_POR_DIA):
    if dias_atraso <= 0:
        return 0
    return dias_atraso * por_dia


# ---------------------------------------------------------------
# Clase padre: Libro
# ---------------------------------------------------------------
class Libro:

    def __init__(self, titulo, autor):
        self.titulo = titulo
        self.autor = autor
        self.__disponible = True

    def esta_disponible(self):
        return self.__disponible

    def prestar(self):
        if self.__disponible:
            self.__disponible = False
            return True
        return False

    def devolver(self):
        self.__disponible = True

    def dias_prestamo(self):
        return DIAS_NORMAL

    def tipo_libro(self):
        return "Libro fisico"

    def __str__(self):
        if self.__disponible:
            estado = "Disponible"
        else:
            estado = "Prestado"
        return self.titulo + " (" + self.autor + ") - " + estado


# ---------------------------------------------------------------
# Clase hija: LibroDigital (hereda de Libro)
# ---------------------------------------------------------------
class LibroDigital(Libro):

    def __init__(self, titulo, autor, megas):
        super().__init__(titulo, autor)
        self.megas = megas

    def prestar(self):
        return True

    def dias_prestamo(self):
        return DIAS_DIGITAL

    def tipo_libro(self):
        return "Libro digital"


# ---------------------------------------------------------------
# Clase Biblioteca
# ---------------------------------------------------------------
class Biblioteca:

    def __init__(self):
        self.__libros = []

    def agregar(self, libro):
        self.__libros.append(libro)

    def buscar(self, titulo):
        for libro in self.__libros:
            if libro.titulo == titulo:
                return libro
        return None

    def buscar_por_numero(self, numero):
        if numero >= 1 and numero <= len(self.__libros):
            return self.__libros[numero - 1]
        else:
            return None

    def disponibles(self):
        lista_disponibles = []
        for libro in self.__libros:
            if libro.esta_disponible():
                lista_disponibles.append(libro)
        return lista_disponibles

    def mostrar(self):
        print()
        print("===== CATALOGO DE LIBROS =====")

        numero = 1
        for libro in self.__libros:
            if libro.esta_disponible():
                estado = "Disponible para prestamo"
            else:
                estado = "No disponible - actualmente prestado"

            print()
            print(numero, ".", libro.titulo)
            print("Autor:", libro.autor)
            print("Tipo:", libro.tipo_libro())
            print("Estado:", estado)
            print("Plazo de prestamo:", libro.dias_prestamo(), "dias")
            print("--------------------------------")
            numero = numero + 1

    def mostrar_opciones(self):
        print()
        print("===== SELECCIONE UN LIBRO =====")

        numero = 1
        for libro in self.__libros:
            if libro.esta_disponible():
                estado = "Disponible"
            else:
                estado = "No disponible - prestado"

            print(numero, ".", libro.titulo, "-", libro.tipo_libro(), "-", estado)
            numero = numero + 1


# ---------------------------------------------------------------
# Datos de ejemplo
# ---------------------------------------------------------------
def crear_biblioteca():
    bib = Biblioteca()
    bib.agregar(Libro("Python basico", "Ana Rojas"))
    bib.agregar(Libro("C++ desde cero", "Luis Vaca"))
    bib.agregar(LibroDigital("Algoritmos", "Eva Paz", 12))
    return bib


# ---------------------------------------------------------------
# Menu principal
# ---------------------------------------------------------------
def menu():
    bib = crear_biblioteca()
    opcion = ""

    while opcion != "0":
        print()
        print("=== BIBLIOTECA ===")
        print("1. Ver libros")
        print("2. Prestar un libro")
        print("3. Devolver un libro")
        print("4. Calcular multa")
        print("0. Salir")

        opcion = input("Elija una opcion: ")

        if opcion == "1":
            bib.mostrar()

        elif opcion == "2":
            print()
            print("===== LIBROS PARA PRESTAMO =====")
            bib.mostrar_opciones()

            numero = int(input("Ingrese el numero del libro que desea solicitar: "))
            libro = bib.buscar_por_numero(numero)

            if libro == None:
                print("El numero ingresado no corresponde a un libro.")
            elif libro.prestar():
                print()
                print("Prestamo realizado correctamente.")
                print("Libro:", libro.titulo)
                print("Tipo:", libro.tipo_libro())
                print("Plazo para devolverlo:", libro.dias_prestamo(), "dias")
            else:
                print("Este libro no esta disponible porque ya fue prestado.")

        elif opcion == "3":
            print()
            print("===== LIBROS PARA DEVOLUCION =====")
            bib.mostrar_opciones()

            numero = int(input("Ingrese el numero del libro que desea devolver: "))
            libro = bib.buscar_por_numero(numero)

            if libro == None:
                print("El numero ingresado no corresponde a un libro.")
            elif libro.esta_disponible():
                print("Este libro ya se encuentra disponible. No necesita devolucion.")
            else:
                libro.devolver()
                print()
                print("Devolucion realizada correctamente.")
                print("El libro", libro.titulo, "ahora esta disponible.")

        elif opcion == "4":
            dias = int(input("Ingrese la cantidad de dias de atraso: "))
            resultado = multa(dias)
            print("La multa que debe pagar es:", resultado, "Bs")

        elif opcion == "0":
            print("Hasta luego")

        else:
            print("Opcion no valida. Intente nuevamente.")


# ---------------------------------------------------------------
# Prueba rapida solicitada por el docente
# Debe mostrar:
# True
# False
# Algoritmos 14
# Disponibles: 2
# ---------------------------------------------------------------
def prueba():
    bib = crear_biblioteca()
    libro = bib.buscar("Python basico")

    if libro == None:
        print("No se encontro el libro para realizar la prueba.")
        return

    print(libro.prestar())
    print(libro.prestar())

    digital = bib.buscar("Algoritmos")
    print(digital.titulo, digital.dias_prestamo())

    print("Disponibles:", len(bib.disponibles()))


prueba()
menu()
