class Empleado:
    
    def __init__(self, nombre, cargo, salario):
        self.nombre = nombre          # Público
        self._cargo = cargo           # Protegido
        self.__salario = salario      # Privado


    def mostrar_nombre(self):
        print("Nombre:", self.nombre)


    def obtener_salario(self):
        return self.__salario

    def modificar_salario(self, nuevo_salario):
        if nuevo_salario > 0:
            self.__salario = nuevo_salario
            print("Salario actualizado correctamente.")
        else:
            print("El salario debe ser mayor que cero.")



class EmpleadoEmpresa(Empleado):

    def mostrar_cargo(self):
        print("Cargo:", self._cargo)



print("=== REGISTRO DE EMPLEADOS ===")

nombre = input("Ingrese el nombre del empleado: ")
cargo = input("Ingrese el cargo del empleado: ")
salario = float(input("Ingrese el salario: "))

empleado = EmpleadoEmpresa(nombre, cargo, salario)

print("\n--- Información Inicial ---")
empleado.mostrar_nombre()
empleado.mostrar_cargo()
print("Salario:", empleado.obtener_salario())

print("\n--- Modificar Salario ---")
nuevo_salario = float(input("Ingrese el nuevo salario: "))
empleado.modificar_salario(nuevo_salario)

print("\n--- Información Actualizada ---")
empleado.mostrar_nombre()
empleado.mostrar_cargo()
print("Salario:", empleado.obtener_salario())