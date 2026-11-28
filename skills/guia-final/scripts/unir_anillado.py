"""Une portadas y guías en un PDF para anillar en doble faz, con TODAS las portadas
del lado derecho (página impar) y cada guía con la paridad con la que fue compilada.

Uso:
  python unir_anillado.py salida.pdf --blanca blanca.pdf \
      --portada general.pdf --dorso-blanco \
      --portada portada-materia1.pdf --cuerpo guia1.pdf --saltear 1 \
      --portada portada-materia2.pdf --cuerpo guia2.pdf --saltear 1

  --portada X      PDF de una página (o X.pdf:N para tomar la página N de un PDF de varias)
  --dorso-blanco   pone una página en blanco detrás de la última portada
  --cuerpo Y       guía compilada en doble faz; con --saltear K se omiten sus primeras K
                   páginas (p. ej. su portada original o una página i en blanco)
  --blanca B       PDF de una página en blanco (se usa para rellenar)

Reglas que aplica:
  * Cada portada debe caer en página impar: si no, inserta una blanca antes.
  * La página k de un cuerpo debe caer en una posición con la misma paridad que k
    (para que el margen interno quede del lado del anillado). Si al saltear K páginas
    la paridad no coincide, inserta una blanca.
Requisito: poppler (pdfseparate, pdfunite, pdfinfo).
"""
import subprocess, sys, tempfile, os, argparse

def paginas(pdf):
    out = subprocess.run(["pdfinfo", pdf], capture_output=True, text=True).stdout
    return int([l for l in out.splitlines() if l.startswith("Pages:")][0].split()[1])

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("salida"); ap.add_argument("--blanca", required=True)
    args, resto = ap.parse_known_args()
    tmp = tempfile.mkdtemp()
    secuencia = []          # lista de rutas de PDFs de una página

    def separar(pdf):
        d = tempfile.mkdtemp(dir=tmp)
        subprocess.run(["pdfseparate", pdf, os.path.join(d, "p-%04d.pdf")], check=True)
        return [os.path.join(d, f) for f in sorted(os.listdir(d))]

    def una_pagina(spec):
        pdf, _, n = spec.partition(":")
        return separar(pdf)[int(n) - 1 if n else 0]

    args.blanca = una_pagina(args.blanca)    # admite "archivo.pdf:N"
    i = 0
    while i < len(resto):
        tok = resto[i]
        if tok == "--portada":
            pag = una_pagina(resto[i + 1]); i += 2
            if len(secuencia) % 2 == 1:          # la próxima posición es par: rellenar
                secuencia.append(args.blanca)
            secuencia.append(pag)
        elif tok == "--dorso-blanco":
            secuencia.append(args.blanca); i += 1
        elif tok == "--cuerpo":
            pdf = resto[i + 1]; i += 2
            k = 0
            if i < len(resto) and resto[i] == "--saltear":
                k = int(resto[i + 1]); i += 2
            pags = separar(pdf)[k:]
            primera = k + 1                       # número de página dentro de la guía
            pos = len(secuencia) + 1              # posición que ocuparía en el anillado
            if (primera % 2) != (pos % 2):
                secuencia.append(args.blanca)
            secuencia.extend(pags)
        else:
            sys.exit(f"argumento desconocido: {tok}")
    subprocess.run(["pdfunite", *secuencia, args.salida], check=True)
    print(f"{args.salida}: {paginas(args.salida)} páginas")
    for n, p in enumerate(secuencia, 1):
        if p == args.blanca:
            print(f"  pág. {n}: en blanco")

if __name__ == "__main__":
    main()
