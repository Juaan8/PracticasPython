class Ascensor:
    def __init__(self, edificio, ubicacion, piso_actual=0):
        self.edificio = edificio          # Público
        self._ubicacion = ubicacion       # Protegido
        self.__piso_actual = piso_actual  # Privado

    def subir(self):
        if self.__piso_actual < 10:
            self.__piso_actual += 1
            print("Subiendo...")
        else:
            print("No puede subir más allá del piso 10.")

    def bajar(self):
        if self.__piso_actual > 0:
            self.__piso_actual -= 1
            print("Bajando...")
        else:
            print("No puede bajar de 0.")

    def get_piso(self):
        return self.__piso_actual

    def mostrar_piso(self):
        print(f"Piso actual: {self.__piso_actual}")


# Programa principal
ascensor = Ascensor("Edificio Atenea", "Bloque A")

while True:
    print("\n===== ASCENSOR =====")
    print("1. Subir")
    print("2. Bajar")
    print("3. Ver piso actual")
    print("4. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        ascensor.subir()
        ascensor.mostrar_piso()

    elif opcion == "2":
        ascensor.bajar()
        ascensor.mostrar_piso()

    elif opcion == "3":
        ascensor.mostrar_piso()

    elif opcion == "4":
        print("Programa finalizado.")
        break

    else:
        print("Opción no válida.")