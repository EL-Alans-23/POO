from personajes.pinguino import Pinguino
import random

class Arquero(Pinguino):

    def __init__(self, nombre, vida, escudo, ataque, arco):
        super().__init__(nombre, vida, escudo, ataque)
        self._arco = arco

    def atacar(self, enemigo):
        probabilidad = random.randint(0, 100)

        if probabilidad <= 30:
            dano = (self._ataque + self._arco) * 2
            print(f"{self.get_nombre()} hace DISPARO CRITICO")
            print(" ")
        else:
            dano = self._ataque + self._arco
            print(f"{self.get_nombre()} disparo de flecha")
            print(" ")

        enemigo.recibir_dano(dano)
        print(" ")

