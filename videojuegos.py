class Personaje:
    def __init__(self, nombre, vida, ataque):
        self.nombre = nombre
        self.vida = vida
        self.ataque = ataque
    def mostrar_estado(self):
        print("Personaje:" , self.nombre)
        print("Vida:" , self.vida)
        print("Ataque:" , self.ataque)  
    
    def atacar(self, enemigo):
        enemigo.vida -= self.ataque
        print(f"{self.nombre} ataca a {enemigo.nombre}")
        print(f"{enemigo.nombre} pierde {self.ataque} puntos de vida")

jugador = Personaje ("Guerrero" , 100 , 20)
enemigo = Personaje ("Dragon" , 120 , 15)

print("=== ESTADO INICIAL ===")

jugador.mostrar_estado()

print()

enemigo.mostrar_estado()

print("\n=== COMBATE ===")

jugador.atacar(enemigo)

print("\n === ESTADO FINAL ===")

jugador.mostrar_estado()

print()

enemigo.mostrar_estado()

print("\n=== COMBATE ===")

jugador.atacar(enemigo)

print("\n === ESTADO FINAL ===")

jugador.mostrar_estado()

print()

enemigo.mostrar_estado()