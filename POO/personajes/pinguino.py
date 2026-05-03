from abc import ABC, abstractmethod
import random


class Pinguino(ABC):

    def __init__(self, nombre, vida, escudo, ataque):
        self._nombre = nombre
        self._vida = vida
        self._vida_max = vida
        self._escudo = escudo
        self._ataque = ataque

    def get_nombre(self):
        return self._nombre

    def get_vida(self):
        return self._vida
    
    # Estado
    def esta_vivo(self):
        return self._vida > 0

    # Recibir daño
    def recibir_dano(self, dano):
        dano_real = dano - self._escudo

        if dano_real < 0:
            dano_real = 1  

        self._escudo = self._escudo - dano
        if self._escudo < 0:
            self._escudo = 0

        self._vida = self._vida - dano_real

        if self._vida < 0:
            self._vida = 0

        print(self._nombre + " recibe", dano_real, "de daño")

    # Atacar
    @abstractmethod
    def atacar(self, enemigo):
        pass


    #     METODO curarse()
    def curarse(self):
        vida_antes = self._vida

        self._vida = self._vida + 50

        if self._vida > self._vida_max:
            self._vida = self._vida_max

        curado = self._vida - vida_antes

        print(f"{self._nombre} se cura {curado} de vida")


    def decidir_accion(self,enemigo):
        if not self.esta_vivo():
            return

        azar = random.randint(0,100)
        if self.get_vida() < 30 and azar <= 50:
            self.curarse()
        else:
                self.atacar(enemigo)