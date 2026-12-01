"""Pruebas de utils.py.  Ejecutar desde la carpeta del proyecto:  pytest"""

import random

import numpy as np

from utils import (AGUA, AGUA_DISPARADA, BARCO, ESLORAS, TAMANO, TOCADO, barco_cabe,
                   colocar_barcos, crear_tablero, ocultar_barcos, pedir_numero,
                   quedan_barcos, recibir_disparo)


def test_tablero_vacio():
    tablero = crear_tablero()
    assert tablero.shape == (TAMANO, TAMANO)
    assert BARCO not in tablero


def test_colocar_barcos_pone_todas_las_casillas():
    random.seed(42)
    tablero = colocar_barcos(crear_tablero())
    assert np.sum(tablero == BARCO) == sum(ESLORAS)       # 2+2+2+3+3+4 = 16, sin solaparse


def test_barco_fuera_del_tablero():
    assert not barco_cabe(crear_tablero(), [(TAMANO - 1, TAMANO - 1), (TAMANO - 1, TAMANO)])


def test_barco_encima_de_otro():
    tablero = crear_tablero()
    tablero[0, 0] = BARCO
    assert not barco_cabe(tablero, [(0, 0), (0, 1)])
    assert barco_cabe(tablero, [(1, 0), (1, 1)])


def test_disparo_tocado_y_agua():
    defensa = crear_tablero()
    ataque = crear_tablero()
    defensa[2, 3] = BARCO
    assert recibir_disparo(defensa, ataque, 2, 3) == TOCADO
    assert defensa[2, 3] == TOCADO and ataque[2, 3] == TOCADO
    assert recibir_disparo(defensa, ataque, 5, 5) == AGUA_DISPARADA
    assert not quedan_barcos(defensa)


def test_ocultar_barcos():
    tablero = crear_tablero()
    tablero[0, 0] = BARCO
    tablero[0, 1] = TOCADO
    oculto = ocultar_barcos(tablero)
    assert oculto[0, 0] == AGUA and oculto[0, 1] == TOCADO
    assert tablero[0, 0] == BARCO                          # el original no cambia


def test_pedir_numero_repite_hasta_que_es_valido(monkeypatch):
    respuestas = iter(["hola", "15", " 7 "])
    monkeypatch.setattr("builtins.input", lambda mensaje: next(respuestas))
    assert pedir_numero("fila: ") == 7


def test_pedir_numero_salir(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda mensaje: "SALIR")
    assert pedir_numero("fila: ") == "salir"
