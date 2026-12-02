# 🚢 HUNDIR LA FLOTA


*Mi proyecto de Python: el juego **Hundir la flota** contra la máquina, desde la terminal.*



## ¿En qué consiste?

- En este juego el jugador compite contra la máquina.
- Cada participante dispone de **6 barcos** (3 de eslora 2, 2 de eslora 3 y 1 de eslora 4) posicionados **al azar** en un tablero de dimensiones **10 x 10**.
- El jugador elige donde disparar, ya que le es solicitada una **fila** y una **columna** teniendo en cuenta que se mueve en un margen de 0 al 9.
- La máquina, dispara **al azar**.
- Si un disparo es **tocado**, quien ha disparado **vuelve a disparar**. Con **agua**, el turno pasa al contrario.
- El ganador del juego será el participante que antes *hunda* todos los barcos del oponente.
- El jugador dispone de la opción de finalizar el juego en el momento que desee, escribiendo la palabra **salir**.




**Los símbolos utilizados, son:** 🟦 agua · 🚢 barco · 💥 tocado · ⬜ agua disparada




![Hundir la flota](img/hundir_la_flota.png)



## Los 4 tableros

| Tablero | Qué muestra |
|---|---|
| 1. jugador | Sus disparos sobre la flota de la máquina |
| 2. defensa jugador | Su flota y los disparos que ha recibido |
| 3. máquina | Los disparos de la máquina sobre su flota |
| 4. defensa máquina | La flota de la máquina, con los barcos **ocultos** |



## Cómo jugar

Es necesario tener instalado **Python 3.10 o superior** ([descargar Python](https://www.python.org/downloads/)).

1. Descargar el juego (o botón verde **Code → Download ZIP** y descomprimirlo):

   ```
   git clone https://github.com/Sheilalbgar/hundir-la-flota-python.git
   cd hundir-la-flota-python
   ```

2. Crear un entorno virtual e instalar la librería necesaria (**NumPy**):

   ```
   python -m venv .venv
   source .venv/Scripts/activate      # Windows (Git Bash)
   # source .venv/bin/activate        # Mac / Linux
   pip install -r requirements.txt
   ```

3. Comenzar a jugar:

   ```
   python main.py
   ```

> Los símbolos son emojis: se ven mejor en la terminal de VS Code o en Windows Terminal.



## Tests

Las funciones del juego tienen pruebas automáticas con **pytest** (tableros, colocación de barcos, disparos y validación de entradas):

```
pip install -r requirements-dev.txt
pytest
```



## Qué demuestra este proyecto

- **Python desde cero:** funciones, bucles, condicionales y control de turnos.
- **NumPy:** los tableros son matrices 10 x 10 y se ocultan los barcos con `np.where`.
- **Código ordenado:** la lógica en `utils.py`, el bucle del juego en `main.py`, constantes en mayúsculas (el tamaño del tablero se cambia en una sola línea) y docstrings en todas las funciones.
- **Validación de entradas:** el juego no se rompe si el usuario escribe algo que no es un número, y repite la pregunta si dispara dos veces a la misma casilla.
- **Tests automáticos** con pytest.

## Estructura del proyecto

```
├── main.py                bucle jugable: turnos, victoria y derrota
├── utils.py               funciones: tableros, barcos, disparos y turnos
├── tests/
│   └── test_utils.py      pruebas con pytest
├── img/                   captura del juego
├── requirements.txt       librerías para jugar (numpy)
├── requirements-dev.txt   librerías para desarrollar (pytest)
├── pyproject.toml         datos del proyecto y configuración de pytest
├── .gitignore
├── LICENSE                licencia MIT
└── README.md
```



## Pueden ser consultadas las reglas oficiales a través de:

- 📄 [Instrucciones oficiales de Hasbro (PDF)](https://www.hasbro.com/common/instruct/battleship.pdf)
- 🎯 [Jugar online](http://es.battleship-game.org/)


## In short (English)

**Hundir la flota** (Battleship) is a terminal game against the computer, written in Python and NumPy: two 10x10 boards, 6 ships placed at random, the player chooses a row and a column and the computer shoots at random; a hit earns another shot. The code is organised in functions (`utils.py`) with the game loop in `main.py`, uppercase constants, docstrings, input validation and automated tests with pytest. Play with `python main.py` after installing `requirements.txt`; run the tests with `pytest`.

---

**Sheila Albarrán García** · [LinkedIn](https://www.linkedin.com/in/sheila-albarr%C3%A1n-garc%C3%ADa-77a861345/) · [GitHub](https://github.com/Sheilalbgar)
