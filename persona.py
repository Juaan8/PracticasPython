class Persona:
    def __init__(self, nombre, edad, ciudad):
        self.nombre = nombre
        self.edad = edad
        self.ciudad = ciudad

    def saludar(self):
        print("Hola, mi nombre es:", self.nombre,
              "tengo", self.edad, "años",
              "vivo en:", self.ciudad)

persona = Persona("Juan", 21, "Machala")
persona.saludar()