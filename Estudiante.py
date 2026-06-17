class Estudiante:

    def __init__(self, nombre, carrera, promedio):
        self.nombre = nombre
        self.__carrera = carrera
        self.__promedio = promedio

    def mostrar_datos(self):
        print("Nombre:", self.nombre)
        print("Carrera:", self.__carrera)
        print("Promedio:", self.__promedio)

    def get_promedio(self):
        return self.__promedio

    def set_promedio(self, nuevo_promedio):
        if 0 <= nuevo_promedio <= 10:
            self.__promedio = nuevo_promedio
        else:
            print("Promedio inválido")


est1 = Estudiante("Carlos", "Desarrollo Web", 8.5)

print("\n=== Datos: ===")

est1.mostrar_datos()

print("Promedio actual:", est1.get_promedio())

est1.set_promedio(9.2)

print("\n=== Datos actualizados: ===")
est1.mostrar_datos()