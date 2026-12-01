

"""
MINI TIENDA - Inventario con Programacion Orientada a Objetos
Basado en el PDF "Clase 10 - Una aplicacion con objetos y buenas practicas".

Ejecutar:
    python mini_tienda.py
"""

# ============================================================
# 1. CONSTANTES
# ============================================================

DIAS_OFERTA = 3
DESCUENTO = 0.5  # 50 % de descuento


# ============================================================
# 2. CLASE PRODUCTO
# ============================================================

class Producto:
    """Representa un producto normal de la tienda."""

    def __init__(self, nombre, precio, stock):
        # Atributos privados: se protegen usando doble guion bajo.
        self.__nombre = nombre
        self.__precio = precio
        self.__stock = stock

    def ver_nombre(self):
        """Devuelve el nombre del producto."""
        return self.__nombre

    def ver_stock(self):
        """Devuelve las unidades disponibles."""
        return self.__stock

    def precio_final(self):
        """Devuelve el precio unitario del producto."""
        return self.__precio

    def vender(self, cantidad):
        """
        Descuenta unidades si la cantidad es positiva
        y no supera el stock disponible.
        Devuelve True si la venta se realiza; False si no.
        """
        if isinstance(cantidad, int) and 0 < cantidad <= self.__stock:
            self.__stock -= cantidad
            return True
        return False

    def reponer(self, cantidad):
        """Aumenta el stock si la cantidad es un entero positivo."""
        if isinstance(cantidad, int) and cantidad > 0:
            self.__stock += cantidad
            return True
        return False

    def __str__(self):
        """Devuelve una descripcion legible del producto."""
        return (
            f"{self.__nombre} - Bs {self.precio_final():g} "
            f"- stock {self.__stock}"
        )


# ============================================================
# 3. CLASE PERECIBLE (HEREDA DE PRODUCTO)
# ============================================================

class Perecible(Producto):
    """Producto que puede tener descuento por vencimiento proximo."""

    def __init__(self, nombre, precio, stock, dias):
        # Inicializa nombre, precio y stock en la clase padre.
        super().__init__(nombre, precio, stock)
        self.dias = dias

    def precio_final(self):
        """
        Si faltan 3 dias o menos para vencer, aplica 50 % de descuento.
        En caso contrario, conserva el precio normal.
        """
        precio = super().precio_final()

        if self.dias <= DIAS_OFERTA:
            return precio * (1 - DESCUENTO)

        return precio


# ============================================================
# 4. CLASE INVENTARIO
# ============================================================

class Inventario:
    """Administra los productos registrados en la tienda."""

    def __init__(self):
        self.__productos = []

    def agregar(self, producto):
        """Agrega un objeto Producto o Perecible al inventario."""
        if isinstance(producto, Producto):
            self.__productos.append(producto)
            return True
        return False

    def buscar(self, nombre):
        """
        Busca un producto por su nombre, sin distinguir
        entre mayusculas y minusculas.
        Devuelve el objeto encontrado o None.
        """
        for producto in self.__productos:
            if producto.ver_nombre().casefold() == nombre.strip().casefold():
                return producto
        return None

    def valor_total(self):
        """Calcula el valor de todo el stock usando el precio final."""
        total = 0

        for producto in self.__productos:
            total += producto.precio_final() * producto.ver_stock()

        return total

    def mostrar(self):
        """Muestra todos los productos del inventario."""
        if not self.__productos:
            print("El inventario esta vacio.")
            return

        for producto in self.__productos:
            print(producto)


# ============================================================
# 5. FUNCIONES DE APOYO PARA EL MENU
# ============================================================

def leer_entero(mensaje):
    """Solicita un numero entero y vuelve a preguntar si hay un error."""
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print("Error: debes introducir un numero entero.")


def cargar_productos_iniciales(inventario):
    """Carga los tres productos utilizados como ejemplo en el PDF."""
    inventario.agregar(Producto("Arroz", 8, 20))
    inventario.agregar(Perecible("Leche", 6, 10, 2))
    inventario.agregar(Producto("Queso", 25, 4))


# ============================================================
# 6. PROGRAMA PRINCIPAL / MENU
# ============================================================

def main():
    """Ejecuta el menu principal de la mini tienda."""

    inventario = Inventario()
    cargar_productos_iniciales(inventario)

    while True:
        print("\n========== MINI TIENDA ==========")
        print("1. Ver productos")
        print("2. Vender producto")
        print("3. Ver valor del inventario")
        print("4. Reponer stock")
        print("0. Salir")

        opcion = input("Opcion: ").strip()

        if opcion == "1":
            print("\n--- PRODUCTOS ---")
            inventario.mostrar()

        elif opcion == "2":
            nombre = input("Producto que desea vender: ").strip()
            producto = inventario.buscar(nombre)

            if producto is None:
                print("No se encontro ese producto.")
                continue

            cantidad = leer_entero("Cantidad que desea vender: ")

            if producto.vender(cantidad):
                print("Venta realizada correctamente.")
                print(f"Stock restante: {producto.ver_stock()}")
            else:
                print("No se pudo realizar la venta.")
                print("Verifica que la cantidad sea positiva y no supere el stock.")

        elif opcion == "3":
            print(f"Valor del inventario: Bs {inventario.valor_total():g}")

        elif opcion == "4":
            nombre = input("Producto que desea reponer: ").strip()
            producto = inventario.buscar(nombre)

            if producto is None:
                print("No se encontro ese producto.")
                continue

            cantidad = leer_entero("Cantidad que desea agregar: ")

            if producto.reponer(cantidad):
                print("Reposicion realizada correctamente.")
                print(f"Nuevo stock: {producto.ver_stock()}")
            else:
                print("La cantidad debe ser un entero positivo.")

        elif opcion == "0":
            print("Gracias por utilizar la mini tienda.")
            break

        else:
            print("Opcion no valida. Elige 1, 2, 3, 4 o 0.")


# Esta condicion permite importar las clases desde otro archivo
# sin ejecutar automaticamente el menu.
if __name__ == "__main__":
    main()
