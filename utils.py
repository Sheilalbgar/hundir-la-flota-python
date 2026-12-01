"""Funciones del juego Hundir la flota: tableros, barcos, disparos y turnos.

El juego consta de 4 tableros de TAMANO x TAMANO:
    tablero_jugador  --dispara-->  tablero_defensa_maquina
    tablero_maquina  --dispara-->  tablero_defensa_jugador
"""

import random

import numpy as np

TAMANO = 10                     # el tablero es de TAMANO x TAMANO casillas (filas y columnas de 0 a 9)
ESLORAS = [2, 2, 2, 3, 3, 4]    # 6 barcos: 3 de eslora 2, 2 de eslora 3 y 1 de eslora 4

AGUA = "🟦"
BARCO = "🚢"
TOCADO = "💥"
AGUA_DISPARADA = "⬜"


# ---------- TABLEROS Y BARCOS ----------

def crear_tablero():
    """Devuelve un tablero de TAMANO x TAMANO lleno de agua."""
    return np.full((TAMANO, TAMANO), AGUA)


def barco_cabe(tablero, nuevo_barco):
    """Devuelve True si todas las casillas del barco están dentro del tablero y libres."""
    for fila, columna in nuevo_barco:
        if fila >= TAMANO or columna >= TAMANO:
            return False          # el barco se sale del tablero
        if tablero[fila, columna] == BARCO:
            return False          # ya hay otro barco en esa casilla
    return True


def colocar_barco_aleatorio(tablero, eslora):
    """Coloca un barco de la eslora indicada en una posición y orientación al azar."""
    while True:
        fila = random.randint(0, TAMANO - 1)
        columna = random.randint(0, TAMANO - 1)
        orientacion = random.choice(["horizontal", "vertical"])

        nuevo_barco = []
        for i in range(eslora):
            if orientacion == "horizontal":
                nuevo_barco.append((fila, columna + i))    # hacia la derecha
            else:
                nuevo_barco.append((fila + i, columna))    # hacia abajo

        if barco_cabe(tablero, nuevo_barco):
            for casilla in nuevo_barco:
                tablero[casilla] = BARCO
            return tablero


def colocar_barcos(tablero):
    """Coloca al azar todos los barcos de ESLORAS en el tablero y lo devuelve."""
    for eslora in ESLORAS:
        colocar_barco_aleatorio(tablero, eslora)
    return tablero


def quedan_barcos(tablero_defensa):
    """Devuelve True si en el tablero queda alguna casilla de barco sin tocar."""
    return BARCO in tablero_defensa


# ---------- DISPAROS ----------

def recibir_disparo(tablero_defensa, tablero_ataque, fila, columna):
    """Marca el disparo en los dos tableros y devuelve el resultado (TOCADO o AGUA_DISPARADA)."""
    if tablero_defensa[fila, columna] == BARCO:
        resultado = TOCADO
        print("¡TOCADO!")
    else:
        resultado = AGUA_DISPARADA
        print("Agua")
    tablero_defensa[fila, columna] = resultado
    tablero_ataque[fila, columna] = resultado
    return resultado


def pedir_numero(mensaje):
    """Pide un número del 0 a TAMANO - 1 hasta que sea válido. Devuelve el número o 'salir'."""
    while True:
        respuesta = input(mensaje).strip().lower()    # minúsculas y sin espacios
        if respuesta == "salir":
            return "salir"
        if respuesta.isdigit() and int(respuesta) < TAMANO:
            return int(respuesta)
        print("Escriba un número del 0 al", TAMANO - 1, "o 'salir'.")


def disparo_jugador(tablero_jugador, tablero_defensa_maquina):
    """Pide fila y columna y dispara. Devuelve 'salir' o el resultado del disparo."""
    while True:
        fila = pedir_numero("Dígame una fila: ")
        if fila == "salir":
            return "salir"
        columna = pedir_numero("Dígame una columna: ")
        if columna == "salir":
            return "salir"

        if tablero_jugador[fila, columna] == AGUA:        # casilla sin disparar: dispara
            return recibir_disparo(tablero_defensa_maquina, tablero_jugador, fila, columna)
        print("Ya había disparado ahí, seleccione otra casilla.")


def disparo_maquina(tablero_maquina, tablero_defensa_jugador):
    """La máquina dispara al azar a una casilla nueva. Devuelve el resultado del disparo."""
    while True:
        fila = random.randint(0, TAMANO - 1)
        columna = random.randint(0, TAMANO - 1)
        if tablero_maquina[fila, columna] == AGUA:
            print("La máquina dispara a fila", fila, "columna", columna)
            return recibir_disparo(tablero_defensa_jugador, tablero_maquina, fila, columna)


# ---------- TURNOS (si es tocado, se repite turno) ----------

def turno_jugador(tablero_jugador, tablero_defensa_jugador, tablero_maquina, tablero_defensa_maquina):
    """El jugador dispara mientras acierte.

    Devuelve 'salir', 'gana' (a la máquina no le quedan barcos) o 'agua' (pasa el turno).
    """
    while True:
        resultado = disparo_jugador(tablero_jugador, tablero_defensa_maquina)
        if resultado == "salir":
            return "salir"
        if not quedan_barcos(tablero_defensa_maquina):
            return "gana"
        if resultado == AGUA_DISPARADA:
            return "agua"
        mostrar_tableros(tablero_jugador, tablero_defensa_jugador, tablero_maquina, tablero_defensa_maquina)
        print("\n¡Ha acertado! Vuelve a disparar.")


def turno_maquina(tablero_maquina, tablero_defensa_jugador):
    """La máquina dispara mientras acierte.

    Devuelve 'gana' (al jugador no le quedan barcos) o 'agua' (pasa el turno).
    """
    while True:
        resultado = disparo_maquina(tablero_maquina, tablero_defensa_jugador)
        if not quedan_barcos(tablero_defensa_jugador):
            return "gana"
        if resultado == AGUA_DISPARADA:
            return "agua"
        print("La máquina ha acertado y vuelve a disparar.")


# ---------- MOSTRAR TABLEROS ----------

def ocultar_barcos(tablero_defensa):
    """Devuelve una copia del tablero con los barcos sin tocar pintados como agua."""
    return np.where(tablero_defensa == BARCO, AGUA, tablero_defensa)


def mostrar_tableros(tablero_jugador, tablero_defensa_jugador, tablero_maquina, tablero_defensa_maquina):
    """Muestra los 4 tableros en una fila; los barcos de la máquina van ocultos."""
    tableros = [tablero_jugador, tablero_defensa_jugador, tablero_maquina, ocultar_barcos(tablero_defensa_maquina)]
    titulos = ["1. jugador", "2. defensa jugador", "3. maquina", "4. defensa maquina"]
    ancho = 2 * TAMANO + 2                                   # cada emoji ocupa dos espacios
    numeros = "  " + " ".join(str(i) for i in range(TAMANO))

    print()
    print("    ".join(titulo.ljust(ancho) for titulo in titulos))
    print("    ".join(numeros.ljust(ancho) for _ in tableros))
    for fila in range(TAMANO):
        print("    ".join(str(fila) + " " + "".join(t[fila]) for t in tableros))
    print(AGUA, "agua   ", BARCO, "barco   ", TOCADO, "tocado   ", AGUA_DISPARADA, "agua disparada")


def mostrar_bienvenida():
    """Muestra el título y las reglas del juego."""
    print("=========================================")
    print("   ¡BIENVENIDO AL JUEGO HUNDIR LA FLOTA!")
    print("=========================================")
    print("Como jugador compite contra la máquina.")
    print("Los barcos de ambos competidores se colocarán de forma aleatoria en un tablero de",
          str(TAMANO) + "x" + str(TAMANO) + ".")
    print("Para disparar le será pedida una fila y después una columna (del 0 al", str(TAMANO - 1) + ").")
    print("Si toca un barco, vuelve a disparar. La máquina, también.")
    print("Se puede finalizar el juego en el momento deseado escribiendo 'salir'.")
