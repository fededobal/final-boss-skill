#!/usr/bin/env bash
# Descarga una carpeta de Google Drive y convierte pptx/ppt/docx/doc a PDF.
# Uso: descargar_y_convertir.sh <url-carpeta-drive> <dir-trabajo>
#   <dir-trabajo>/drive  -> archivos originales
#   <dir-trabajo>/pdf    -> PDFs convertidos (sin audio ni video embebido)
# Requisitos: pipx (gdown), LibreOffice (soffice), zip.
set -euo pipefail
URL="$1"; W="$2"
mkdir -p "$W/drive" "$W/sinmedia" "$W/pdf"

# 1) Descarga. gdown falla a veces con archivos grandes o por cuota: se reintenta con -c (continúa).
( cd "$W/drive" && pipx run gdown --folder "$URL" -O . 2>&1 | grep -v '%|' | tail -5 ) || true
( cd "$W/drive" && pipx run gdown --folder -c "$URL" -O . 2>&1 | grep -v '%|' | tail -5 ) || true

# 2) Quitar audio y video embebidos de una COPIA de cada pptx: si no, el PDF pesa cientos de MB.
find "$W/drive" -type f \( -iname '*.pptx' -o -iname '*.docx' \) -print0 | while IFS= read -r -d '' f; do
  rel="${f#$W/drive/}"; dst="$W/sinmedia/$rel"; mkdir -p "$(dirname "$dst")"; cp "$f" "$dst"
  zip -q -d "$dst" 'ppt/media/*.m4a' 'ppt/media/*.mp4' 'ppt/media/*.wav' 'ppt/media/*.mp3' \
       'ppt/media/*.mov' 'ppt/media/*.wmv' >/dev/null 2>&1 || true
done
find "$W/drive" -type f \( -iname '*.ppt' -o -iname '*.doc' \) -print0 | while IFS= read -r -d '' f; do
  rel="${f#$W/drive/}"; dst="$W/sinmedia/$rel"; mkdir -p "$(dirname "$dst")"; cp "$f" "$dst"; done

# 3) Convertir con LibreOffice en modo headless (PowerPoint y Keynote se traban con diálogos).
command -v soffice >/dev/null || { echo "Falta LibreOffice: brew install --cask libreoffice"; exit 1; }
find "$W/sinmedia" -type f \( -iname '*.pptx' -o -iname '*.ppt' -o -iname '*.docx' -o -iname '*.doc' \) -print0 |
while IFS= read -r -d '' f; do
  rel="$(dirname "${f#$W/sinmedia/}")"; mkdir -p "$W/pdf/$rel"
  soffice --headless --convert-to pdf --outdir "$W/pdf/$rel" "$f" >/dev/null 2>&1 || echo "FALLÓ: $f"
done
echo "== PDFs convertidos =="; find "$W/pdf" -name '*.pdf' -exec ls -lh {} \; | awk '{print $5, $9}'
echo "== Otros archivos descargados (PDFs originales, videos, zips) =="
find "$W/drive" -type f ! \( -iname '*.pptx' -o -iname '*.ppt' -o -iname '*.docx' -o -iname '*.doc' \) | head -50
