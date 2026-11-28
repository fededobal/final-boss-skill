"""Arma el paquete de verificación de citas: cada página citada en la guía, con su texto y las líneas
de la guía que la citan. Así el verificador compara afirmación contra fuente sin buscar nada.

Uso: python3 citas.py <claves.json> <dir-salida> cap*.tex
Deja <dir-salida>/<capitulo>.md (uno por .tex con citas) y <dir-salida>/RESUMEN.md con las citas que
apuntan a una página o archivo inexistente (errores seguros) y las que no tienen regla.

claves.json (rutas relativas a la carpeta del json; las fuentes salen de extraer_texto.sh):
{
  "macros": ["lib", "teo", "fte"],          # macros de cita a revisar (no pongas las de exámenes)
  "reglas": [
    {"macro": "lib", "patron": "^(?P<p>.+)$",
     "archivo": "fuentes/LIBRO.txt", "marca": "=== p {p} ===", "desfase": 12},
    {"macro": "teo", "patron": "^(?P<t>[^|]+)\\|(?P<p>.+)$",
     "archivo": "fuentes/{t} *.txt", "marca": "=== p {p} ==="},
    {"macro": "teo", "patron": "^(?P<t>[^|]+)\\|(?P<p>.+)$", "mapa": {"t": {"dns": "dns-slides"}},
     "archivo": "fuentes/{t}.txt", "marca": "=== p {p} ==="},
    {"macro": "fte", "patron": "^GoF p\\.\\s*(?P<p>.+)$", "archivo": "fuentes/GoF.txt",
     "marca": "=== p {p} ===", "desfase": 20}
  ]
}
Cada llamada se convierte en texto: sus argumentos unidos por "|" (\\teo{4\\_1}{18} -> "4_1|18"); si
tiene varias referencias separadas por ";", se revisa cada una. Gana la primera regla cuyo patrón
coincide. El grupo "p" puede ser rango o lista ("28–32", "14, 16"): se toman hasta 3 páginas.
"desfase" = página del PDF menos página impresa. "archivo" admite comodines (glob).
"""
import glob, json, os, re, sys
from collections import defaultdict

MAX_CHARS = 1500   # texto por página: alcanza para verificar y no infla el paquete

def leer_args(s, i):
    """Lee {..}{..} desde s[i]; devuelve (lista de args, posición final)."""
    args = []
    while i < len(s) and s[i] == "{":
        nivel, j = 0, i
        while j < len(s):
            if s[j] == "{" and s[j - 1] != "\\": nivel += 1
            elif s[j] == "}" and s[j - 1] != "\\":
                nivel -= 1
                if nivel == 0: break
            j += 1
        args.append(s[i + 1:j]); i = j + 1
    return args, i

def limpiar(a):
    a = a.replace("\\_", "_").replace("\\#", "#").replace("~", " ").replace("--", "–")
    return re.sub(r"\\[a-zA-Z]+\s*", "", a).strip()

def paginas(p):
    p = p.strip()
    m = re.fullmatch(r"(\d+)\s*[–-]\s*(\d+)", p)
    if m:
        a, b = int(m[1]), int(m[2])
        if b < a: b = int(str(a)[:-len(m[2])] + m[2])   # "247-9" -> 249
        return list(range(a, min(b, a + 2) + 1))
    nums = [int(x) for x in re.findall(r"\d+", p)]
    return nums[:3]

_cache = {}
def texto_pagina(archivo, marca):
    if archivo not in _cache:
        bloques, actual = {}, None
        with open(archivo, encoding="utf-8", errors="replace") as f:
            for linea in f:
                if linea.startswith("=== "):
                    actual = linea.strip(); bloques[actual] = []
                elif actual:
                    bloques[actual].append(linea.rstrip())
        _cache[archivo] = bloques
    b = _cache[archivo].get(marca)
    return None if b is None else "\n".join(b)[:MAX_CHARS]

def main():
    conf_path, out = sys.argv[1], sys.argv[2]
    tex = sys.argv[3:]
    conf = json.load(open(conf_path, encoding="utf-8"))
    base = os.path.dirname(os.path.abspath(conf_path))
    macros = conf["macros"]
    rx = re.compile(r"\\(" + "|".join(map(re.escape, macros)) + r")(?![a-zA-Z])\s*")
    os.makedirs(out, exist_ok=True)
    errores, sin_regla, total = [], [], 0

    for t in tex:
        lineas = open(t, encoding="utf-8").read().split("\n")
        por_pagina = defaultdict(list)          # (archivo, marca) -> [(línea, contexto, ref)]
        for n, linea in enumerate(lineas, 1):
            if linea.lstrip().startswith("%"): continue
            for m in rx.finditer(linea):
                args, _ = leer_args(linea, m.end())
                if not args: continue
                total += 1
                texto = "|".join(limpiar(a) for a in args)
                ctx = linea.strip()[:400]
                for ref in [r.strip() for r in texto.split(";") if r.strip()]:
                    regla = next((r for r in conf["reglas"] if r["macro"] == m[1]
                                  and re.search(r["patron"], ref)), None)
                    donde = f"{os.path.basename(t)}:{n}"
                    if not regla:
                        sin_regla.append(f"{donde} \\{m[1]}{{{ref}}}"); continue
                    g = re.search(regla["patron"], ref).groupdict()
                    for k, mapa in regla.get("mapa", {}).items():
                        g[k] = mapa.get(g[k], g[k])
                    patron_arch = os.path.join(base, regla["archivo"].format(**{k: v for k, v in g.items() if k != "p"}))
                    archs = sorted(glob.glob(patron_arch))
                    if not archs:
                        errores.append(f"{donde} \\{m[1]}{{{ref}}}: no hay archivo {patron_arch}"); continue
                    for p in paginas(g.get("p", "")) or [None]:
                        if p is None:
                            errores.append(f"{donde} \\{m[1]}{{{ref}}}: sin número de página"); continue
                        marca = regla["marca"].format(p=p + regla.get("desfase", 0), **{k: v for k, v in g.items() if k != "p"})
                        if texto_pagina(archs[0], marca) is None:
                            errores.append(f"{donde} \\{m[1]}{{{ref}}}: {os.path.basename(archs[0])} no tiene «{marca}»")
                        else:
                            por_pagina[(archs[0], marca)].append((n, ctx, ref))
        if not por_pagina: continue
        nombre = os.path.splitext(os.path.basename(t))[0]
        with open(os.path.join(out, nombre + ".md"), "w", encoding="utf-8") as f:
            f.write(f"# Citas de {os.path.basename(t)}\n\nPor cada página citada: su texto y las líneas que la citan.\n")
            for (arch, marca), usos in sorted(por_pagina.items(), key=lambda kv: kv[1][0][0]):
                f.write(f"\n## {os.path.basename(arch)} {marca}\n```\n{texto_pagina(arch, marca)}\n```\n")
                for n, ctx, ref in usos:
                    f.write(f"- L{n} [{ref}]: {ctx}\n")
    with open(os.path.join(out, "RESUMEN.md"), "w", encoding="utf-8") as f:
        f.write(f"# Resumen\n\n{total} citas revisadas.\n\n## Citas a página o archivo inexistente ({len(errores)})\n")
        f.writelines(f"- {e}\n" for e in errores)
        f.write(f"\n## Sin regla en claves.json ({len(sin_regla)})\n")
        f.writelines(f"- {e}\n" for e in sin_regla)
    print(f"{total} citas; {len(errores)} a páginas inexistentes; {len(sin_regla)} sin regla -> {out}/RESUMEN.md")

if __name__ == "__main__":
    main()
