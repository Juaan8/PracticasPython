# Clase Libros
class Libros:
    def __init__(self, titulo, autor, cantidad):
        self.titulo = titulo          # Público
        self._autor = autor           # Protegido
        self.__cantidad = cantidad    # Privado

    def ingresar_libros(self, cantidad):
        self.__cantidad += cantidad
        print(f"\nSe agregaron {cantidad} ejemplares de '{self.titulo}'.")

    def prestar(self):
        if self.__cantidad > 0:
            self.__cantidad -= 1
            print(f"\nLibro prestado: {self.titulo}")
        else:
            print(f"\nNo hay existencias de '{self.titulo}'.")

    def mostrar_datos(self):
        print("================================")
        print(f"Título    : {self.titulo}")
        print(f"Autor     : {self._autor}")
        print(f"Cantidad  : {self.__cantidad}")
        print(f"Estado    : {self.disponibilidad()}")

    def disponibilidad(self):
        if self.__cantidad > 0:
            return "Disponible"
        else:
            return "Agotado"


# Creación de objetos
libro1 = Libros("Base De Datos", "Gabriel García", 5)
libro2 = Libros("Algebra Aplicada", "Miguel Murillo", 3)
libro3 = Libros("Marketing", "Cristina Aguilera", 1)
libro4 = Libros("Mecatronica", "Junior Salinas", 0)

# Arreglo de libros
inventario = [libro1, libro2, libro3, libro4]

# Menú principal
while True:
    print("\n========== SISTEMA DE BIBLIOTECA ==========")
    print("1. Mostrar inventario")
    print("2. Prestar libro")
    print("3. Ingresar libros")
    print("4. Mostrar disponibilidad")
    print("5. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        print("\n========= INVENTARIO =========")
        for libro in inventario:
            libro.mostrar_datos()

    elif opcion == "2":
        print("\nLibros disponibles:")
        for i, libro in enumerate(inventario, start=1):
            print(f"{i}. {libro.titulo}")

        num = int(input("Seleccione el libro a prestar: "))
        if 1 <= num <= len(inventario):
            inventario[num - 1].prestar()
        else:
            print("Opción inválida.")

    elif opcion == "3":
        print("\nLibros registrados:")
        for i, libro in enumerate(inventario, start=1):
            print(f"{i}. {libro.titulo}")

        num = int(input("Seleccione el libro: "))
        if 1 <= num <= len(inventario):
            cantidad = int(input("Cantidad a ingresar: "))
            inventario[num - 1].ingresar_libros(cantidad)
        else:
            print("Opción inválida.")

    elif opcion == "4":
        print("\n========= DISPONIBILIDAD =========")
        for libro in inventario:
            print(f"{libro.titulo}: {libro.disponibilidad()}")

    elif opcion == "5":
        print("\nGracias por utilizar el sistema.")
        break

    else:
        print("\nOpción no válida. Intente nuevamente.")