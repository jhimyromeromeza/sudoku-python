from flask import Flask, render_template, request
import copy
import time

from generator import generar_sudoku
from algorithms import resolver_backtracking, resolver_fuerza_bruta

app = Flask(__name__)

# Sudoku global
sudoku_actual = None

# Resultados separados
resultado_backtracking = None
resultado_fuerza = None

tiempo_backtracking = None
tiempo_fuerza = None


@app.route("/")
def index():
    global sudoku_actual

    if sudoku_actual is None:
        sudoku_actual = generar_sudoku()

    return render_template(
        "index.html",
        sudoku=sudoku_actual,
        backtracking=resultado_backtracking,
        fuerza=resultado_fuerza,
        t_back=tiempo_backtracking,
        t_fuerza=tiempo_fuerza
    )


# ---------------- GENERAR ----------------
@app.route("/generar", methods=["POST"])
def generar():

    global sudoku_actual
    global resultado_backtracking, resultado_fuerza
    global tiempo_backtracking, tiempo_fuerza

    sudoku_actual = generar_sudoku()

    resultado_backtracking = None
    resultado_fuerza = None
    tiempo_backtracking = None
    tiempo_fuerza = None

    return render_template(
        "index.html",
        sudoku=sudoku_actual,
        backtracking=None,
        fuerza=None,
        t_back=None,
        t_fuerza=None
    )


@app.route("/resolver", methods=["POST"])
def resolver():

    global sudoku_actual
    global resultado_backtracking, resultado_fuerza
    global tiempo_backtracking, tiempo_fuerza

    if sudoku_actual is None:
        sudoku_actual = generar_sudoku()

    # Dos copias del mismo sudoku
    tablero_backtracking = copy.deepcopy(sudoku_actual)
    tablero_fuerza = copy.deepcopy(sudoku_actual)

    # ---------------- BACKTRACKING ----------------
    inicio = time.perf_counter()
    resolver_backtracking(tablero_backtracking)
    fin = time.perf_counter()

    resultado_backtracking = tablero_backtracking
    tiempo_backtracking = round(fin - inicio, 6)

    # ---------------- FUERZA BRUTA ----------------
    inicio = time.perf_counter()
    resolver_fuerza_bruta(tablero_fuerza)
    fin = time.perf_counter()

    resultado_fuerza = tablero_fuerza
    tiempo_fuerza = round(fin - inicio, 6)

    # evitar división por cero
    if tiempo_backtracking > 0 and tiempo_fuerza > 0:
        ratio = round(tiempo_fuerza / tiempo_backtracking, 2)
    else:
        ratio = None

    return render_template(
        "index.html",
        sudoku=sudoku_actual,
        backtracking=resultado_backtracking,
        fuerza=resultado_fuerza,
        t_back=tiempo_backtracking,
        t_fuerza=tiempo_fuerza,
        ratio=ratio
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)