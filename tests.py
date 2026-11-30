import random
from lcs import lcs_recursivo, lcs_hirschberg, lcs_tabular


def es_subsecuencia(sub, cadena):
    it = iter(cadena)
    return all(c in it for c in sub)


def comprobar_caso(x, y, probar_rec=True, long_esperada=None):
    rb = lcs_hirschberg(x, y)
    rc = lcs_tabular(x, y)

    assert len(rb) == len(rc), f"Longitud distinta B vs C: {len(rb)} != {len(rc)}"
    assert es_subsecuencia(rb, x) and es_subsecuencia(rb, y), "B no es subsecuencia valida"
    assert es_subsecuencia(rc, x) and es_subsecuencia(rc, y), "C no es subsecuencia valida"

    if long_esperada is not None:
        assert len(rc) == long_esperada, f"Esperaba {long_esperada}, salio {len(rc)}"

    if probar_rec:
        ra = lcs_recursivo(x, y)
        assert len(ra) == len(rc), f"Longitud distinta A vs C: {len(ra)} != {len(rc)}"
        assert es_subsecuencia(ra, x) and es_subsecuencia(ra, y), "A no es subsecuencia valida"


def main():
    comprobar_caso("", "", long_esperada=0)
    comprobar_caso("ABCD", "", long_esperada=0)
    comprobar_caso("", "ABCD", long_esperada=0)
    comprobar_caso("A", "AAAA", long_esperada=1)
    comprobar_caso("AAAA", "A", long_esperada=1)
    comprobar_caso("ABC", "DEF", long_esperada=0)
    comprobar_caso("ABCBDAB", "BDCABA", long_esperada=4)

    a_t3 = "ACCGGTCGAGTGCGCGGAAGCCGGCCGAA"
    b_t3 = "GTCGTTCGGAATGCCGTTGCTCTGTAAA"
    comprobar_caso(a_t3, b_t3, probar_rec=False, long_esperada=20)

    random.seed(123)
    for _ in range(60):
        la = random.randint(0, 9)
        lb = random.randint(0, 9)
        x = "".join(random.choices("ACGT", k=la))
        y = "".join(random.choices("ACGT", k=lb))
        comprobar_caso(x, y, probar_rec=True)

    for la, lb in [(50, 50), (120, 40), (40, 120), (200, 200), (300, 150)]:
        x = "".join(random.choices("ACGT", k=la))
        y = "".join(random.choices("ACGT", k=lb))
        comprobar_caso(x, y, probar_rec=False)

    print("Todos los tests pasaron correctamente.")


if __name__ == "__main__":
    main()