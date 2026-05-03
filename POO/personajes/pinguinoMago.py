from personajes.pinguino import Pinguino
import random

class Mago(Pinguino):

    def __init__(self, nombre, vida, escudo, ataque, libro):
        super().__init__(nombre, vida, escudo, ataque)
        self._libro = libro

    def atacar(self, enemigo):
        probabilidad = random.randint(0, 100)

        if probabilidad <= 30:
            dano = (self._ataque + self._libro) * 2
            print(f"{self.get_nombre()} lanza HECHIZO CRITICO")
            print(" ")
        else:
            dano = self._ataque + self._libro
            print(f"{self.get_nombre()} lanza un hechizo")
            print(" ")

        enemigo.recibir_dano(dano)
        print(" ")

