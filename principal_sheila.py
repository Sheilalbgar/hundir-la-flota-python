
# JUEGO "HUNDIR LA FLOTA" 
# El jugador juega contra la máquina.
# El juego consta de 4 tableros de 10x10:
#   tablero_jugador  --dispara-->  tablero_defensa_maquina
#   tablero_maquina  --dispara-->  tablero_defensa_jugador
# Símbolos: 🟦 agua, 🚢 barco, 💥 tocado, ⬜ agua disparada

import random
import numpy as np


agua = "🟦"
barco = "🚢"
tocado = "💥"
agua_disparada = "⬜"    # dos espacios en la cuadricula


# ---------- TABLEROS Y BARCOS ----------

def crear_tablero():
    return np.full((10, 10), agua)


def barco_cabe(tablero, nuevo_barco):
    for fila, columna in nuevo_barco:
        if fila > 9 or columna > 9:
            return False          # cuando el barco se sale del tablero
        elif tablero[fila, columna] == barco:
            return False          # cuando ya hay otro barco en esa casilla
    return True


def colocar_barco_aleatorio(tablero, eslora):
    while True:
        fila = random.randint(0, 9)
        columna = random.randint(0, 9)
        orientacion = random.choice(["horizontal", "vertical"])

        nuevo_barco = []
        for i in range(eslora):
            if orientacion == "horizontal":
                nuevo_barco.append((fila, columna + i))    # hacia la derecha
            else:
                nuevo_barco.append((fila + i, columna))    # hacia abajo

        if barco_cabe(tablero, nuevo_barco):
            for casilla in nuevo_barco:
                tablero[casilla] = barco
            return tablero


def colocar_barcos(tablero):
    for eslora in [2, 2, 2, 3, 3, 4]:     # 6 barcos
        colocar_barco_aleatorio(tablero, eslora)
    return tablero


# ---------- DISPAROS ----------

def recibir_disparo(tablero_defensa, tablero_ataque, fila, columna):
    if tablero_defensa[fila, columna] == barco:
        resultado = tocado
        print("¡TOCADO!")
    else:
        resultado = agua_disparada
        print("Agua")
    tablero_defensa[fila, columna] = resultado
    tablero_ataque[fila, columna] = resultado


def pedir_numero(mensaje):
    while True:
        respuesta = input(mensaje).lower()       # cualquier escritura en minúsculas
        if respuesta == "salir":                 
            return "salir"
        elif respuesta in ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9"]:   
            return int(respuesta)
        else:                                   
            print("Escriba un número del 0 al 9 o 'salir'.")


def disparo_jugador(tablero_jugador, tablero_defensa_maquina):
    while True:
        fila = pedir_numero("Dígame una fila: ")
        if fila == "salir":
            return "salir"
        columna = pedir_numero("Dígame una columna: ")
        if columna == "salir":
            return "salir"

        if tablero_jugador[fila, columna] == agua:       # casilla sin disparar: dispara
            recibir_disparo(tablero_defensa_maquina, tablero_jugador, fila, columna)
            return "disparado"
        else:                                   # ya disparó ahí: vuelve a preguntar
            print("Ya había disparado ahí, seleccione otra casilla.")


def disparo_maquina(tablero_maquina, tablero_defensa_jugador):
    while True:
        fila = random.randint(0, 9)
        columna = random.randint(0, 9)
        if tablero_maquina[fila, columna] == agua:
            print("La máquina dispara a fila", fila, "columna", columna)
            recibir_disparo(tablero_defensa_jugador, tablero_maquina, fila, columna)
            return


# ---------- MOSTRAR TABLEROS ----------

def mostrar_tableros(tablero_jugador, tablero_defensa_jugador, tablero_maquina, tablero_defensa_maquina):
    # ocultar los barcos de la máquina para que el jugador no los vea
    tablero_defensa_maquina_oculto = np.where(tablero_defensa_maquina == barco, agua, tablero_defensa_maquina)

    # muestra los 4 tableros en una sola fila, uno al lado del otro
    print()
    print("1. jugador                 2. defensa jugador         3. maquina                 4. defensa maquina")
    print("  0 1 2 3 4 5 6 7 8 9        0 1 2 3 4 5 6 7 8 9        0 1 2 3 4 5 6 7 8 9        0 1 2 3 4 5 6 7 8 9")
    for fila in range(10):
        print(fila, "".join(tablero_jugador[fila]), "   ",
              fila, "".join(tablero_defensa_jugador[fila]), "   ",
              fila, "".join(tablero_maquina[fila]), "   ",
              fila, "".join(tablero_defensa_maquina_oculto[fila]))
    print(agua, "agua   ", barco, "barco   ", tocado, "tocado   ", agua_disparada, "agua disparada")


# ---------- JUEGO ----------

print("=========================================")
print("   ¡BIENVENIDO AL JUEGO HUNDIR LA FLOTA!")
print("=========================================")
print("Como jugador compite contra la máquina.")
print("Los barcos de ambos competidores se colocarán de forma aleatoria en un tablero de 10x10.")
print("Para disparar le será pedida una fila y después una columna (del 0 al 9).")
print("Se puede finalizar el juego en el momento deseado escribiendo 'salir'.")
respuesta = input("\nPulse Enter para comenzar el juego: ").lower()
if respuesta == "salir":
    print("\n¡Hasta la próxima!")
    exit()

# Los cuatro tableros
tablero_jugador = crear_tablero()
tablero_defensa_jugador = colocar_barcos(crear_tablero())
tablero_maquina = crear_tablero()
tablero_defensa_maquina = colocar_barcos(crear_tablero())

while True:
    mostrar_tableros(tablero_jugador, tablero_defensa_jugador, tablero_maquina, tablero_defensa_maquina)

    # Turno del jugador
    print("\n--- SU TURNO ---")
    if disparo_jugador(tablero_jugador, tablero_defensa_maquina) == "salir":
        print("\nHa decidido finalizar el juego. ¡Gracias por jugar, hasta la próxima!")
        break
    if barco not in tablero_defensa_maquina:
        print("\n¡ENHORABUENA, HA GANADO! Hundió toda la flota de la máquina. ¡Hasta la próxima!")
        break

    # Turno de la máquina
    print("\n--- TURNO DE LA MAQUINA ---")
    disparo_maquina(tablero_maquina, tablero_defensa_jugador)
    if barco not in tablero_defensa_jugador:
        print("\n¡HA PERDIDO! La máquina hundió toda su flota. ¡Hasta la próxima!")
        break

    # Pausa para que el jugador lea lo que ha pasado
    respuesta = input("\nPulse Enter para continuar: ").lower()
    if respuesta == "salir":
        print("\nHa decidido finalizar el juego. ¡Gracias por jugar, hasta la próxima!")
        break
