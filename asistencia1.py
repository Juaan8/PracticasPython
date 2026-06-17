class Asistencia:
    def __init__(self, nombre_estudiante, curso, asistencias):
        self.nombre_estudiante = nombre_estudiante   # Público
        self._curso = curso                          # Protegidocmd
    def mostrar_datos(self):
        print("\n===== DATOS DEL ESTUDIANTE =====")
        print("Nombre:", self.nombre_estudiante)
        print("Curso:", self._curso)
        print("Asistencias:", self.__asistencias)


estudiante = Asistencia("Manuel Orozco", "Programación", 5)

while True:
    print("\n===== CONTROL DE ASISTENCIA =====")
    print("1. Registrar asistencia")
    print("2. Ver asistencias")
    print("3. Mostrar datos")
    print("4. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        estudiante.registrar_asistencia()

    elif opcion == "2":
        print("Total asistencias:", estudiante.get_asistencias())

    elif opcion == "3":
        estudiante.mostrar_datos()

    elif opcion == "4":
        print("Programa finalizado.")
        break

    else:
        print("Opción no válida.")