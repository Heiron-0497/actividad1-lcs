import csv
import os

try:
    import matplotlib.pyplot as plt
except ImportError:
    print("matplotlib no esta instalado. Instalalo con 'pip install matplotlib' para generar las graficas.")
    raise SystemExit(0)


def main():
    ruta_csv = os.path.join("resultados", "tabla_resultados.csv")
    if not os.path.exists(ruta_csv):
        print("No se encontro resultados/tabla_resultados.csv. Ejecuta primero benchmark.py.")
        return

    tamanos_todos = []
    t_b, t_c = [], []
    m_b, m_c = [], []
    tamanos_a, t_a = [], []

    with open(ruta_csv, "r", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            if not row["caso"].startswith("aleatoria_"):
                continue
            n = int(row["n"])
            tamanos_todos.append(n)
            t_b.append(float(row["b_ms"]))
            t_c.append(float(row["c_ms"]))
            m_b.append(float(row["b_kb"]) / 1024.0)
            m_c.append(float(row["c_kb"]) / 1024.0)
            if row["a_ms"] != "":
                tamanos_a.append(n)
                t_a.append(float(row["a_ms"]))

    # Grafica 1: Tiempo de CPU (escala logaritmica en ambos ejes para distinguir todos los tamanos)
    plt.figure(figsize=(7.5, 4.5))
    plt.plot(tamanos_a, t_a, marker="^", label="A - Recursiva directa")
    plt.plot(tamanos_todos, t_b, marker="o", label="B - Hirschberg")
    plt.plot(tamanos_todos, t_c, marker="s", label="C - DP Tabular")
    plt.xscale("log")
    plt.yscale("log")
    plt.xlabel("Longitud de las cadenas (n = m, escala log)")
    plt.ylabel("Tiempo de CPU (ms, escala log)")
    plt.title("Comparacion de tiempo de ejecucion")
    plt.grid(True, which="both", linestyle="--", alpha=0.4)
    plt.legend()
    plt.tight_layout()
    plt.savefig(os.path.join("resultados", "tiempos.png"), dpi=150)
    plt.close()

    # Grafica 2: Memoria maxima (Hirschberg vs DP Tabular)
    plt.figure(figsize=(7.5, 4.5))
    plt.plot(tamanos_todos, m_b, marker="o", label="B - Hirschberg")
    plt.plot(tamanos_todos, m_c, marker="s", label="C - DP Tabular")
    plt.xlabel("Longitud de las cadenas (n = m)")
    plt.ylabel("Pico de memoria (MB)")
    plt.title("Comparacion de uso maximo de memoria")
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.legend()
    plt.tight_layout()
    plt.savefig(os.path.join("resultados", "memoria.png"), dpi=150)
    plt.close()

    print("Graficas guardadas en resultados/tiempos.png y resultados/memoria.png")


if __name__ == "__main__":
    main()