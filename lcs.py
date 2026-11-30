import sys
import time

sys.setrecursionlimit(10000)


def lcs_recursivo(x, y, max_segundos=None):
    """Version A: recursiva directa sin memorizacion."""
    n = len(x)
    m = len(y)
    inicio = time.process_time() if max_segundos is not None else 0.0
    llamadas = 0

    def resolver(i, j):
        nonlocal llamadas
        if max_segundos is not None:
            llamadas += 1
            if llamadas % 10000 == 0 and (time.process_time() - inicio) > max_segundos:
                raise TimeoutError("Tiempo maximo superado")

        if i == n or j == m:
            return ""
        if x[i] == y[j]:
            return x[i] + resolver(i + 1, j + 1)

        op1 = resolver(i + 1, j)
        op2 = resolver(i, j + 1)
        if len(op1) >= len(op2):
            return op1
        return op2

    return resolver(0, 0)


def _ultima_fila(a, b):
    """Calcula solo la ultima fila de longitudes usando dos vectores."""
    m = len(b)
    ant = [0] * (m + 1)
    act = [0] * (m + 1)

    for ch_a in a:
        for j, ch_b in enumerate(b, 1):
            if ch_a == ch_b:
                act[j] = ant[j - 1] + 1
            else:
                act[j] = ant[j] if ant[j] >= act[j - 1] else act[j - 1]
        ant, act = act, ant

    return ant


def _hirschberg_rec(x, y):
    n = len(x)
    m = len(y)

    if n == 0 or m == 0:
        return ""
    if n == 1:
        return x if x in y else ""
    if m == 1:
        return y if y in x else ""

    mitad = n // 2
    fila_izq = _ultima_fila(x[:mitad], y)
    fila_der = _ultima_fila(x[mitad:][::-1], y[::-1])

    mejor = -1
    corte = 0
    for j in range(m + 1):
        suma = fila_izq[j] + fila_der[m - j]
        if suma > mejor:
            mejor = suma
            corte = j

    del fila_izq, fila_der

    izq = _hirschberg_rec(x[:mitad], y[:corte])
    der = _hirschberg_rec(x[mitad:], y[corte:])
    return izq + der


def lcs_hirschberg(x, y):
    """Version B: divide y conquista de Hirschberg."""
    if len(x) < len(y):
        x, y = y, x
    return _hirschberg_rec(x, y)


def lcs_tabular(x, y):
    """Version C: programacion dinamica con tabla completa."""
    n = len(x)
    m = len(y)
    dp = [[0] * (m + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        ch_x = x[i - 1]
        fila_ant = dp[i - 1]
        fila_act = dp[i]
        for j in range(1, m + 1):
            if ch_x == y[j - 1]:
                fila_act[j] = fila_ant[j - 1] + 1
            else:
                fila_act[j] = fila_ant[j] if fila_ant[j] >= fila_act[j - 1] else fila_act[j - 1]

    res = []
    i, j = n, m
    while i > 0 and j > 0:
        if x[i - 1] == y[j - 1]:
            res.append(x[i - 1])
            i -= 1
            j -= 1
        elif dp[i - 1][j] >= dp[i][j - 1]:
            i -= 1
        else:
            j -= 1

    res.reverse()
    return "".join(res)