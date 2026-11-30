import csv
import os
import platform
import random
import time
import tracemalloc
from lcs import lcs_recursivo, lcs_hirschberg, lcs_tabular

SEMILLA = 2026
ALFABETO = "ACGT"
LIMITE_REC_SEG = 2.0


def generar_cadena(longitud, alfabeto=ALFABETO):
    return "".join(random.choices(alfabeto, k=longitud))


def medir_algoritmo(funcion, x, y, funcion_mem=None):
    # Pasada 1: solo tiempo de CPU (sin tracemalloc para no distorsionar tiempos)
    reps = 0
    inicio = time.process_time()
    while True:
        resultado = funcion(x, y)
        reps += 1
        total = time.process_time() - inicio
        if total >= 0.1 or reps >= 50000:
            break
    tiempo_ms = (total / reps) * 1000.0

    # Pasada 2: pico de memoria por separado
    f_mem = funcion_mem if funcion_mem is not None else funcion
    tracemalloc.start()
    f_mem(x, y)
    _, pico = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    mem_kb = pico / 1024.0

    return tiempo_ms, mem_kb, len(resultado)


def ejecutar_pruebas():
    random.seed(SEMILLA)
    os.makedirs("resultados", exist_ok=True)

    # 8 parejas aleatorias crecientes + 3 casos de control
    casos = []
    for n in [8, 10, 12, 13, 100, 500, 1000, 1500]:
        casos.append((f"aleatoria_{n}", generar_cadena(n), generar_cadena(n)))

    base_1000 = generar_cadena(1000)
    casos.append(("identicas_1000", base_1000, base_1000))
    casos.append(("sin_comunes_1000", "A" * 1000, "C" * 1000))
    casos.append(("desigual_1000x50", generar_cadena(1000), generar_cadena(50)))

    filas_csv = []

    print(f"Entorno: Python {platform.python_version()} | {platform.system()} {platform.machine()}")
    print("-" * 102)
    print(f"{'Caso':<18} {'Tam':<10} {'A_ms':>10} {'A_KB':>9} {'B_ms':>10} {'B_KB':>9} {'C_ms':>10} {'C_KB':>10} {'LCS':>6}")
    print("-" * 102)

    for nombre, x, y in casos:
        tam = f"{len(x)}x{len(y)}"

        # Version A con limite de tiempo
        try:
            ta, ma, la = medir_algoritmo(
                lambda a, b: lcs_recursivo(a, b, LIMITE_REC_SEG),
                x, y,
                funcion_mem=lambda a, b: lcs_recursivo(a, b, LIMITE_REC_SEG * 5),
            )
            a_ms_txt = f"{ta:.3f}"
            a_kb_txt = f"{ma:.1f}"
        except TimeoutError:
            ta, ma, la = None, None, None
            a_ms_txt = f">{LIMITE_REC_SEG:.0f}s"
            a_kb_txt = "-"

        # Version B (Hirschberg)
        tb, mb, lb = medir_algoritmo(lcs_hirschberg, x, y)

        # Version C (DP Tabular)
        tc, mc, lc = medir_algoritmo(lcs_tabular, x, y)

        # Verificacion cruzada en cada caso
        assert lb == lc, f"Error en {nombre}: B={lb}, C={lc}"
        if la is not None:
            assert la == lc, f"Error en {nombre}: A={la}, C={lc}"

        print(f"{nombre:<18} {tam:<10} {a_ms_txt:>10} {a_kb_txt:>9} "
              f"{tb:>10.3f} {mb:>9.1f} {tc:>10.3f} {mc:>10.1f} {lc:>6}")

        filas_csv.append({
            "caso": nombre,
            "n": len(x),
            "m": len(y),
            "a_ms": "" if ta is None else f"{ta:.4f}",
            "a_kb": "" if ma is None else f"{ma:.2f}",
            "b_ms": f"{tb:.4f}",
            "b_kb": f"{mb:.2f}",
            "c_ms": f"{tc:.4f}",
            "c_kb": f"{mc:.2f}",
            "lcs_len": lc,
        })

    ruta_csv = os.path.join("resultados", "tabla_resultados.csv")
    with open(ruta_csv, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(filas_csv[0].keys()))
        writer.writeheader()
        writer.writerows(filas_csv)

    print("-" * 102)
    print(f"Resultados guardados en {ruta_csv}")


if __name__ == "__main__":
    ejecutar_pruebas()