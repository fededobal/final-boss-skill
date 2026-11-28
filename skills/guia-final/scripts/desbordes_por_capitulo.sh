#!/usr/bin/env bash
# Compila cada capítulo por separado y lista errores y desbordes (Overfull) con su archivo y líneas.
# El log de la compilación completa no dice de qué archivo viene cada desborde; esto sí.
# Uso (desde la carpeta fuente): desbordes_por_capitulo.sh cap*.tex
# Requiere que exista preambulo.tex y que el archivo principal defina \MateriaCorta y \MateriaLarga
# (acá se definen con valores de prueba).
set -uo pipefail
for f in "$@"; do
  b="${f%.tex}"
  printf '\\newcommand{\\MateriaCorta}{X}\\newcommand{\\MateriaLarga}{X}\n\\input{preambulo}\n\\begin{document}\n\\input{%s}\n\\end{document}\n' "$b" > "t_$b.tex"
  xelatex -interaction=nonstopmode "t_$b.tex" >/dev/null 2>&1
  e=$(grep -c '^!' "t_$b.log"); o=$(grep 'Overfull \\hbox' "t_$b.log" | awk '{gsub(/[()pt]/,"",$3); if ($3+0 > 3) print}' )
  if [ "$e" != "0" ] || [ -n "$o" ]; then
    echo "== $f: errores=$e"; grep -A2 '^!' "t_$b.log" | head -6
    echo "$o" | sed 's/.*(\(.*\) too wide).*lines \(.*\)/   \1 de más en líneas \2/'
  fi
  rm -f "t_$b".*
done
echo "(se ignoran desbordes de 3 pt o menos: no se ven)"
