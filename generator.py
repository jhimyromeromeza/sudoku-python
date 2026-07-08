import random
import copy


# -----------------------------
# Verifica si un número es válido
# -----------------------------
def es_valido(tablero, fila, col, num):

    # Revisar fila
    for x in range(9):
        if tablero[fila][x] == num:
            return False

    # Revisar columna
    for x in range(9):
        if tablero[x][col] == num:
            return False

    # Revisar bloque 3x3
    inicio_fila = (fila // 3) * 3
    inicio_col = (col // 3) * 3

    for i in range(3):
        for j in range(3):
            if tablero[inicio_fila + i][inicio_col + j] == num:
                return False

    return True


# -----------------------------
# Llena completamente el tablero
# -----------------------------
def llenar_tablero(tablero):

    for fila in range(9):
        for col in range(9):

            if tablero[fila][col] == 0:

                numeros = list(range(1, 10))
                random.shuffle(numeros)

                for num in numeros:

                    if es_valido(tablero, fila, col, num):

                        tablero[fila][col] = num

                        if llenar_tablero(tablero):
                            return True

                        tablero[fila][col] = 0

                return False

    return True


# -----------------------------
# Elimina números para crear el Sudoku
# -----------------------------
def eliminar_celdas(tablero, vacias=45):

    puzzle = copy.deepcopy(tablero)

    eliminadas = 0

    while eliminadas < vacias:

        fila = random.randint(0, 8)
        col = random.randint(0, 8)

        if puzzle[fila][col] != 0:
            puzzle[fila][col] = 0
            eliminadas += 1

    return puzzle


# -----------------------------
# Función principal
# -----------------------------
def generar_sudoku():

    tablero = [[0 for _ in range(9)] for _ in range(9)]

    llenar_tablero(tablero)

    sudoku = eliminar_celdas(tablero, 45)

    return sudoku