import copy

# ---------------------------------------
# VALIDACIÓN COMPLETA (BACKTRACKING)
# ---------------------------------------
def es_valido(tablero, fila, col, num):

    # Validar fila
    for x in range(9):
        if tablero[fila][x] == num:
            return False

    # Validar columna
    for x in range(9):
        if tablero[x][col] == num:
            return False

    # Validar bloque 3x3
    inicio_fila = (fila // 3) * 3
    inicio_col = (col // 3) * 3

    for i in range(3):
        for j in range(3):
            if tablero[inicio_fila + i][inicio_col + j] == num:
                return False

    return True


# ---------------------------------------
# VALIDACIÓN FUERZA BRUTA
# (solo fila y columna)
# ---------------------------------------
def es_valido_fb(tablero, fila, col, num):

    # Validar fila
    for x in range(9):
        if tablero[fila][x] == num:
            return False

    # Validar columna
    for x in range(9):
        if tablero[x][col] == num:
            return False

    return True


# ---------------------------------------
# BUSCAR CASILLA VACÍA
# ---------------------------------------
def buscar_vacio(tablero):

    for i in range(9):
        for j in range(9):
            if tablero[i][j] == 0:
                return i, j

    return None


# ---------------------------------------
# BACKTRACKING
# ---------------------------------------
def resolver_backtracking(tablero):

    pos = buscar_vacio(tablero)

    if pos is None:
        return True

    fila, col = pos

    for num in range(1, 10):

        if es_valido(tablero, fila, col, num):

            tablero[fila][col] = num

            if resolver_backtracking(tablero):
                return True

            tablero[fila][col] = 0

    return False


# ---------------------------------------
# FUERZA BRUTA
# ---------------------------------------
def resolver_fuerza_bruta(tablero):

    pos = buscar_vacio(tablero)

    if pos is None:
        return True

    fila, col = pos

    for num in range(1, 10):

        if es_valido_fb(tablero, fila, col, num):

            tablero[fila][col] = num

            if resolver_fuerza_bruta(tablero):
                return True

            tablero[fila][col] = 0

    return False