#!/usr/bin/env bash
# Renderiza un PDF y arma mosaicos de páginas para revisarlas con la herramienta Read.
# Uso: revisar_pdf.sh <pdf> <dir-salida> [paginas-por-mosaico=9] [dpi=50] [primera] [ultima]
# Deja <dir-salida>/mosaico-1.png, mosaico-2.png, ... (3 columnas) y, antes, lista las páginas casi vacías
# (menos de 600 caracteres de texto): se detectan sin mirar imágenes.
# Requisitos: poppler; Python con Pillow (se crea un venv en <dir-salida>/venv la primera vez).
set -euo pipefail
PDF="$1"; D="$2"; K="${3:-9}"; DPI="${4:-50}"; A="${5:-1}"
Z="${6:-$(pdfinfo "$PDF" | awk '/^Pages/{print $2}')}"
HERE="$(cd "$(dirname "$0")" && pwd)"
mkdir -p "$D"; rm -f "$D"/pag-*.png "$D"/mosaico-*.png
[ -x "$D/venv/bin/python" ] || { python3 -m venv "$D/venv" && "$D/venv/bin/pip" -q install pillow; }
for p in $(seq "$A" "$Z"); do
  c=$(pdftotext -f "$p" -l "$p" "$PDF" - 2>/dev/null | tr -d "[:space:]" | wc -c)
  if [ "$c" -lt 600 ]; then echo "casi vacía: pág. $p ($c caracteres)"; fi
done
pdftoppm -r "$DPI" -png -f "$A" -l "$Z" "$PDF" "$D/pag"
"$D/venv/bin/python" "$HERE/mosaico.py" "$D" "$K"
ls "$D"/mosaico-*.png
