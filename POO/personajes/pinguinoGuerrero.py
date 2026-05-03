from personajes.pinguino import Pinguino
import random

class Guerrero(Pinguino):

    def __init__(self, nombre, vida, escudo, ataque, espada):
        super().__init__(nombre, vida, escudo, ataque)
        self._espada = espada

    def atacar(self, enemigo):
        probabilidad = random.randint(0, 100)

        if probabilidad <= 30:
            dano = (self._ataque + self._espada) * 2
            print(f"{self.get_nombre()} hace CRITICO")
            print(" ")
        else:
            dano = self._ataque + self._espada
            print(f"{self.get_nombre()} conecta el espadazo")
            print(" ")
        enemigo.recibir_dano(dano)
        print(" ")

