class Auto:
    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo
        self.velocidad = 0

    def acelerar(self):
        self.velocidad += 10
        print("Velocidad:", self.velocidad)

    def frenar(self):
        self.velocidad -= 5
        print("Velocidad:", self.velocidad)


auto = Auto("Toyota", "Yaris")

auto.acelerar()
auto.acelerar()
auto.frenar()