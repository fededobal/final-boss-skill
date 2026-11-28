#!/usr/bin/env bash
# Extrae texto de un PDF con una marca por página, para poder citar.
# Uso: extraer_texto.sh <pdf> <salida.txt> <etiqueta> [desfase]
#   etiqueta: "Libro p." o "T 3_1 d." (aparece en cada marca)
#   desfase:  página del PDF menos página impresa (libros con prólogo). Por defecto 0.
#             Para calcularlo: pdftotext -f N -l N libro.pdf - | tail -3  (mirá el número impreso).
# Si una página sale vacía, el PDF es escaneado: leelo como imagen con la herramienta Read (pages).
# Requisito: poppler (brew install poppler).
set -euo pipefail
PDF="$1"; OUT="$2"; ETQ="$3"; OFF="${4:-0}"
N=$(pdfinfo "$PDF" | awk '/^Pages/{print $2}')
: > "$OUT"
for p in $(seq 1 "$N"); do
  echo "=== [$ETQ $((p-OFF))] ===" >> "$OUT"
  pdftotext -f "$p" -l "$p" "$PDF" - | grep -v -E '^\s*$' >> "$OUT" || true
done
vacias=$(awk '/^=== /{if(prev) n++; prev=1; next} {prev=0} END{print n+0}' "$OUT")
echo "$OUT: $(wc -l < "$OUT") líneas, $N páginas, ~$vacias páginas sin texto"
