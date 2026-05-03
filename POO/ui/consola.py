from personajes.pinguinoArquero import Arquero
from personajes.pinguinoGuerrero import Guerrero
from personajes.pinguinoMago import Mago

class Consola:

    @staticmethod
    def mostrar_estado(jugador, enemigo):
        print(f"{jugador.get_nombre()} tiene {jugador.get_vida()} de vida")
        print()
        print(f"{enemigo.get_nombre()} tiene {enemigo.get_vida()} de vida")
        print()

    @staticmethod
    def menu():
        print("OPCIONES")
        print("1. Atacar")
        print("2. Curarse")

        try:
            return int(input("Elegí una opción: "))
        except:
            return 0

    @staticmethod
    def menu_personajes():
        while True:
            print("OPCIONES")
            print("1. Guerrero")
            print("2. Arquero")
            print("3. Mago")

            try:
                opcion = int(input("Elegí tu personaje: "))
            except:
                continue

            if opcion == 1:
                return Guerrero("Jugador Guerrero", 100, 20, 15, 5)
            elif opcion == 2:
                return Arquero("Jugador Arquero", 100, 10, 20, 3)
            elif opcion == 3:
                return Mago("Jugador Mago", 100, 5, 25, 4)

    @staticmethod
    def menu_personajes_enemigo():
        while True:
            print("OPCIONES PARA TU ENEMIGO")
            print("1. Guerrero")
            print("2. Arquero")
            print("3. Mago")

            try:
                opcion = int(input("Elegí el enemigo: "))
            except:
                continue

            if opcion == 1:
                return Guerrero("Enemigo Guerrero", 100, 20, 15, 5)
            elif opcion == 2:
                return Arquero("Enemigo Arquero", 100, 10, 20, 3)
            elif opcion == 3:
                return Mago("Enemigo Mago", 100, 5, 25, 4)
            
    @staticmethod
    def gano_jugador(jugador):
        print("Ganó " + jugador.get_nombre())

    @staticmethod
    def gano_jugador(enemigo):
        print("Ganó " + enemigo.get_nombre())
