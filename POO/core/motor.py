from ui.consola import Consola

class Juego:

    def inicio(self):

        jugador = Consola.menu_personajes()
        print(" ")
        enemigo = Consola.menu_personajes_enemigo()
        print(" ")

        while jugador and enemigo and jugador.esta_vivo() and enemigo.esta_vivo():

            Consola.mostrar_estado(jugador, enemigo)
            print(" ")

            opcion = Consola.menu()
            print(" ")

            if opcion == 1:
                jugador.atacar(enemigo)
            elif opcion == 2:
                jugador.curarse()

            if not enemigo.esta_vivo():
                Consola.gano_jugador(enemigo)
                break

            enemigo.decidir_accion(jugador)

            if not jugador.esta_vivo():
                Consola.gano_enemigo(jugador)
                break