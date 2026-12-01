

class Libro:
    def __init__(self, titulo, autor):
        self.titulo = titulo
        self.autor = autor
        self.__disponible = True

    def __str__(self):
        return self.titulo + " (" + self.autor + ")"

    def esta_disponible(self):
        return self.__disponible

    def prestar(self):
        if self.__disponible:
            self.__disponible = False
            return True
        return False

    def devolver(self):
        self.__disponible = True


l1 = Libro("Python basico", "Ana Rojas")
l2 = Libro("C++ desde cero", "Luis Vaca")

print(l1)  # Python basico (Ana Rojas)
print(l2.autor)  # Luis Vaca

class LibroDigital(Libro):
    def __init__(self, titulo, autor, megas):
        super().__init__(titulo, autor)
        self.megas = megas


d = LibroDigital("Algoritmos", "Eva Paz", 12)

print(d)          # Algoritmos (Eva Paz) - disponible
print(d.megas, "megas")    # 12
print(d.prestar())  # True