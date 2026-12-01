"""Juego Hundir la flota: bucle de la partida (las funciones están en utils.py).

Para jugar:  python main.py
"""

from utils import (crear_tablero, colocar_barcos, mostrar_bienvenida, mostrar_tableros,
                   turno_jugador, turno_maquina)


def jugar():
    """Prepara los cuatro tableros y alterna los turnos hasta que alguien gane o el jugador salga."""
    mostrar_bienvenida()
    respuesta = input("\nPulse Enter para comenzar el juego: ").strip().lower()
    if respuesta == "salir":
        print("\n¡Hasta la próxima!")
        return

    # Los cuatro tableros
    tablero_jugador = crear_tablero()
    tablero_defensa_jugador = colocar_barcos(crear_tablero())
    tablero_maquina = crear_tablero()
    tablero_defensa_maquina = colocar_barcos(crear_tablero())

    while True:
        mostrar_tableros(tablero_jugador, tablero_defensa_jugador, tablero_maquina, tablero_defensa_maquina)

        # Turno del jugador (repite mientras toque barco)
        print("\n--- SU TURNO ---")
        resultado = turno_jugador(tablero_jugador, tablero_defensa_jugador, tablero_maquina, tablero_defensa_maquina)
        if resultado == "salir":
            print("\nHa decidido finalizar el juego. ¡Gracias por jugar, hasta la próxima!")
            break
        if resultado == "gana":
            mostrar_tableros(tablero_jugador, tablero_defensa_jugador, tablero_maquina, tablero_defensa_maquina)
            print("\n¡ENHORABUENA, HA GANADO! Hundió toda la flota de la máquina. ¡Hasta la próxima!")
            break

        # Turno de la máquina (repite mientras toque barco)
        print("\n--- TURNO DE LA MAQUINA ---")
        if turno_maquina(tablero_maquina, tablero_defensa_jugador) == "gana":
            mostrar_tableros(tablero_jugador, tablero_defensa_jugador, tablero_maquina, tablero_defensa_maquina)
            print("\n¡HA PERDIDO! La máquina hundió toda su flota. ¡Hasta la próxima!")
            break

        # Pausa para que el jugador lea lo que ha pasado
        respuesta = input("\nPulse Enter para continuar: ").strip().lower()
        if respuesta == "salir":
            print("\nHa decidido finalizar el juego. ¡Gracias por jugar, hasta la próxima!")
            break


if __name__ == "__main__":
    jugar()
