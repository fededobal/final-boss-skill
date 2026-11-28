"""Verifica que cada pregunta del inventario de evaluaciones esté en la guía, sin gastar modelo.

Uso: python3 cobertura.py <inventario.tsv> cap*.tex
inventario.tsv: separado por tabulaciones, con encabezado. Usa las columnas `examen`, `n` y `frase`
(4 a 10 palabras textuales y distintivas del enunciado, que se transcriban igual en LaTeX: evitá
fórmulas y código). Las demás columnas (opciones, marca, de_quien, respuesta…) se ignoran acá.

Resultado por pregunta: OK archivo:línea · PARCIAL (≥75 % de las palabras cerca) · FALTA.
Al final lista cada \\dudosa con su línea, para cotejar con la tabla de respuestas dudosas.
"""
import csv, re, sys, unicodedata

def normalizar(s):
    s = re.sub(r"\\[a-zA-Z]+\*?(\[[^\]]*\])?", " ", s)        # comandos LaTeX (deja los argumentos)
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9]+", " ", s).strip()

def main():
    inv, tex = sys.argv[1], [a for a in sys.argv[2:] if a != "-v"]
    # Texto normalizado de toda la guía, con el mapa posición -> (archivo, línea)
    texto, mapa, dudosas = [], [], []
    pos = 0
    for t in tex:
        for n, linea in enumerate(open(t, encoding="utf-8"), 1):
            if linea.lstrip().startswith("%"): continue
            if "\\dudosa" in linea: dudosas.append(f"{t}:{n}: {linea.strip()[:120]}")
            s = normalizar(linea) + " "
            texto.append(s); mapa.append((pos, t, n)); pos += len(s)
    guia = "".join(texto)

    def ubicar(i):
        lo, hi = 0, len(mapa) - 1
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if mapa[mid][0] <= i: lo = mid
            else: hi = mid - 1
        return f"{mapa[lo][1]}:{mapa[lo][2]}"

    filas = list(csv.DictReader(open(inv, encoding="utf-8"), delimiter="\t"))
    cuenta = {"OK": 0, "PARCIAL": 0, "FALTA": 0}
    for f in filas:
        frase = normalizar(f.get("frase", ""))
        if not frase: continue
        i = guia.find(frase)
        if i >= 0:
            estado, donde = "OK", ubicar(i)
        else:
            palabras = [w for w in frase.split() if len(w) > 2] or frase.split()
            mejor, donde = 0, ""
            ancla = max(palabras, key=len)              # la palabra más larga ancla la búsqueda
            for m in re.finditer(r"\b" + re.escape(ancla) + r"\b", guia):
                ventana = guia[max(0, m.start() - 250): m.start() + 250]
                k = sum(1 for w in palabras if re.search(r"\b" + re.escape(w) + r"\b", ventana))
                if k > mejor: mejor, donde = k, ubicar(m.start())
            estado = "PARCIAL" if mejor >= 0.75 * len(palabras) else "FALTA"
            if estado == "FALTA": donde = ""
        cuenta[estado] += 1
        if estado != "OK" or "-v" in sys.argv:
            print(f"{estado}\t{f.get('examen','')}\t{f.get('n','')}\t{donde}\t{f.get('frase','')}")
    print(f"\n== {len(filas)} preguntas: {cuenta['OK']} OK, {cuenta['PARCIAL']} PARCIAL, {cuenta['FALTA']} FALTA")
    print(f"== {len(dudosas)} \\dudosa (cotejá con la tabla de respuestas dudosas):")
    for d in dudosas: print("  " + d)

if __name__ == "__main__":
    main()
