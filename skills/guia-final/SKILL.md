---
name: guia-final
description: Arma una guía de estudio en PDF (LaTeX, para imprimir en blanco y negro, doble faz y anillada) para el final de una materia universitaria, a partir de las teorías, la bibliografía y los finales anteriores (a menudo en Google Drive, en pptx o fotos escaneadas); y une varias guías en un solo anillado con portadas unificadas, todas del lado derecho. Usala siempre que el usuario, desde la carpeta del proyecto de una materia, pida “haceme la guía” o “el PDF de esta materia” (aunque no dé más datos: la skill explora la carpeta y pregunta el resto con un cuestionario), pida un resumen, apunte, guía o “PDF para estudiar” para un final o parcial, quiera convertir el material de una cátedra en algo para imprimir, pida resolver finales anteriores dentro de una guía, pida revisar o auditar una guía ya hecha (que estén todos los finales, que no contradiga la teoría), o quiera juntar guías de varias materias para imprimir, aunque no diga “guía” ni “LaTeX”.
---

# Guía de estudio para un final

Producís un PDF de estudio que el usuario va a **imprimir en blanco y negro, doble faz y anillado**, y del que va a
estudiar para un examen concreto. Lo que lo hace útil no es resumir la teoría, sino que esté **orientado a cómo se
pregunta en los finales de esa cátedra**: qué temas aparecen, qué trampas se repiten y cómo lee la cátedra las
opciones. Todo con fuente citada, con muchos diagramas y fácil de leer.

Leé `references/cuestionario.md` antes de preguntar nada, `references/contenido.md` antes de escribir contenido,
`references/latex.md` antes de escribir LaTeX y `references/revision.md` antes de revisar. Leé cada uno recién cuando
llegás a ese paso.

**Fuentes de verdad** (regla fija de la skill, no se pregunta): teorías de la cátedra, libros y evaluaciones con
corrección docente clara (incluye respuestas oficiales de Moodle o de promoción). Las marcas del alumno sin corregir
no lo son. Qué hacer cuando chocan: `references/revision.md`.

**Si solo piden revisar una guía que ya existe**, salteá los pasos 1–4: leé el README y la guía, y andá al paso 5.

## Economía de uso
Objetivo: el mismo resultado con el menor uso posible. Reglas para toda la skill:
- **Cada cosa se lee una vez.** Los exámenes se transcriben una sola vez a notas estructuradas (el inventario de la
  revisión sale de ahí) y las fuentes se extraen una sola vez a texto con marcas de página, en `auditoria/` del
  proyecto (no en el scratchpad), para reutilizarlas en revisiones y guías futuras.
- **Primero scripts, después modelo**: lo que se puede contar, buscar o comparar con un script (`cobertura.py`,
  `citas.py`, desbordes, páginas casi vacías) no lo hace un agente.
- **Modelo más barato según la tarea** (tabla en `references/revision.md`): Haiku busca y transcribe texto, Sonnet
  transcribe fotos, verifica, edita y mira mosaicos, y el modelo de la sesión solo decide lo dudoso.
- **Instructivo común en un archivo** (`auditoria/instrucciones.md`) y prompts de agente de tres líneas. Cada agente
  trabaja sobre archivos distintos y deja un reporte corto en archivo.
- Rondas siguientes **solo sobre lo que cambió**; mosaicos solo de las páginas tocadas.

## 1. Explorar la carpeta y hacer el cuestionario
El uso normal es este: el usuario abre la carpeta del proyecto de la materia y pide “haceme la guía” (o “el PDF para
el final”) sin más datos. **No le pidas que te lo explique en texto**: explorá la carpeta y después preguntá todo con
la herramienta `AskUserQuestion`, siguiendo `references/cuestionario.md`:
1. **Exploración silenciosa** (sin preguntar nada): nombre de la materia, README/CLAUDE.md, teorías, teóricos,
   finales, libros, apuntes y links de Drive que ya estén en el repo, guías anteriores y `.gitignore`. Anotá el
   inventario en el scratchpad.
2. **Cuestionario por rondas**: material → fuentes de verdad → examen y formato. Ofrecé como opciones lo que
   encontraste (“Usar `teorias/` (12 PDF)”); la opción “Otro” sirve para pegar links de Drive o rutas.
3. **Ronda de prioridades**, después de hojear los índices de las teorías y los finales: qué temas dominar y cuáles
   dejar en blanco, con los temas reales de la materia como opciones. Después, la ronda de salida (carpeta,
   `.gitignore`, anillado).
4. Resumí en 5–8 líneas lo que entendiste y arrancá sin pedir otra confirmación.

No preguntes lo que el usuario ya dijo en su mensaje ni lo que la exploración responde sin ambigüedad. Lo que se
pueda inferir del material (formato del examen, temas), inferilo, pero ofrecelo como opción “Inferirlo del material”
para que el usuario pueda corregirlo.

## 2. Conseguir y convertir el material
```bash
bash scripts/descargar_y_convertir.sh "<url de la carpeta>" <scratchpad>/material
```
Descarga con gdown (si la carpeta es privada, gdown usa las cookies del usuario; si igual falla, usá el conector de
Google Drive), quita el audio y video embebidos en los pptx (si no, cada PDF pesa cientos de MB y GitHub rechaza
archivos de más de 100 MB) y convierte con LibreOffice en modo headless (`brew install --cask libreoffice` si falta;
PowerPoint y Keynote se traban con diálogos al automatizarlos). Antes de mover archivos al repo, mirá qué hay en el
destino y preguntá dónde va cada cosa. Los videos van al `.gitignore` (`*.mp4`).

Extraé el texto de teorías y libros con marcas de página para poder citar:
```bash
bash scripts/extraer_texto.sh teoria.pdf <scratchpad>/txt/T_3_1.txt "T 3_1 d."
bash scripts/extraer_texto.sh libro.pdf  <scratchpad>/txt/libro.txt "Libro p." <desfase>
```
Si un PDF no tiene texto (fotos de finales), leelo como imagen con Read.

## 3. Leer todo antes de escribir
Orden: **finales primero** (y exámenes de promoción o cuestionarios Moodle con respuesta oficial, si hay), después
teorías, después bibliografía. Volcá lo que leés a notas en `auditoria/` para no perderlo si el contexto se compacta:
`notas_finales.md` con la transcripción **textual y completa** de cada pregunta (es lo que después va a la guía y al
inventario de la revisión; si queda bien, nunca hay que volver a abrir un examen). Seguí la sección 1 de
`references/contenido.md`: registrá qué marcas de las fotos son de corrección docente y cuáles del alumno, y
**verificá con evidencia cómo lee la cátedra “puede”**. Dos materias de la misma facultad lo leían distinto; no lo
supongas.

Si delegás en subagentes, usá el reparto de modelos de `references/revision.md`: `model: "haiku"` para transcribir
exámenes que ya tienen texto y buscar en las fuentes; `model: "sonnet"` para transcribir fotos, compactar LaTeX,
compilar y revisar mosaicos. El modelo de la sesión (sin `model`) queda solo para decidir respuestas dudosas: tintas
mezcladas, conflictos entre fuentes, contrastar una clave con la teoría.

## 4. Escribir la guía
Copiá `assets/preambulo.tex` a la carpeta fuente y armá `guia.tex` como en `references/latex.md`. Estructura:
1. Índice (en el dorso de la portada) y **estrategia de examen**.
2. Teoría por tema, en orden de prioridad, con cajas de definición y de trampas, todo citado, y **muchos diagramas
   y gráficos, sobre todo en los temas más difíciles de entender** (mecanismos, conceptos abstractos, pares que se
   confunden). Es lo que más ayuda a estudiar desde el papel; el tipo de diagrama según el concepto está en
   `references/contenido.md` (“Diagramas y gráficos”).
3. Si la materia tiene niveles o modelos, una matriz “¿qué existe en cada uno?” y las trampas que se repiten.
4. Temas que el usuario no va a estudiar: resumen mínimo y tabla de **preguntas regalo**.
5. **Todos** los finales y exámenes de promoción resueltos (cada pregunta, no una selección) en tablas compactas,
   agrupados por tema, con las variantes juntas y las dudosas marcadas; al final, una tabla de “respuestas dudosas
   o que contradicen la teoría”.
6. Repaso de último momento (una página).

En toda la guía, los ejemplos de la teoría van **textuales** (enunciado, datos, código o consulta y diagrama, en
letra chica), nunca solo citados: el usuario estudia únicamente con la guía impresa. Ver `references/contenido.md`
(“Ejemplos de la teoría” y “Finales resueltos”).

Escribí en castellano rioplatense, claro y directo. Usá los términos de la cátedra. Si dos fuentes de verdad no
coinciden (libro y teoría, o corrección docente y teoría), mostralo con las dos citas, marcá `\dudosa` y recomendá qué
responder. Una marca del alumno que contradice la teoría no es un conflicto: se responde según la teoría y se aclara.

## 5. Revisar: cobertura, fidelidad y maqueta
Seguí `references/revision.md`. Son tres controles, con scripts primero y modelo después:
- **Cobertura** (`scripts/cobertura.py`): cada pregunta de cada evaluación está en la guía, con su enunciado textual
  completo, la respuesta, el porqué y la cita, de modo que se pueda practicar solo con la guía.
- **Fidelidad** (`scripts/citas.py`): cada cita contra el texto de la página citada, y cada respuesta contra la
  teoría, los libros y las correcciones docentes.
- **Maqueta**: los comandos de abajo.

```bash
xelatex -interaction=nonstopmode guia.tex && xelatex -interaction=nonstopmode guia.tex
bash scripts/desbordes_por_capitulo.sh cap*.tex
bash scripts/revisar_pdf.sh guia.pdf <scratchpad>/revision 9 50
```
`revisar_pdf.sh` lista primero las páginas casi vacías. Mirá **todos** los mosaicos con Read en la primera ronda; en
las siguientes, solo los de las páginas que cambiaron. No entregues con diagramas superpuestos o fuera del margen, títulos solos al pie
de página, páginas casi vacías o un índice de más de una página. Si te pasás del límite de páginas: menos texto en los
temas no prioritarios, nunca menos diagramas en el prioritario ni en los temas difíciles. Mirá en grande
(110–130 dpi) los diagramas de los temas difíciles. La tabla de problemas conocidos está en `references/latex.md`.

Compilar y revisar se repite muchas veces: dejá los pasos en un script (`.sh` en el scratchpad) y ejecutalo con
`bash script.sh`. Claude Code bloquea por seguridad las líneas compuestas que borran archivos (`rm`, `find -delete`
mezclados con `cd`, bucles o variables) y hay que pedir permiso cada vez; en un script con rutas fijas no pasa. Para
limpiar previsualizaciones viejas, que el script las sobrescriba en lugar de borrarlas.

## 6. Portada y anillado
Adaptá `assets/portadas-ejemplo.tex` (mismo diseño para todas las materias; solo cambian textos, decoración,
antes/después, tarjetas y cita). Para el PDF final (una guía sola o varias juntas):
```bash
python3 scripts/unir_anillado.py "Guía para el final.pdf" --blanca portadas.pdf:4 \
   --portada portadas.pdf:2 --cuerpo guia.pdf --saltear 1
python3 scripts/unir_anillado.py "Guías para los finales.pdf" --blanca portadas.pdf:4 \
   --portada portadas.pdf:1 --dorso-blanco \
   --portada portadas.pdf:2 --cuerpo guia-a.pdf --saltear 1 \
   --portada portadas.pdf:3 --cuerpo guia-b.pdf --saltear 1
```
El script pone cada portada en página impar (lado derecho al abrir el anillado) y respeta la paridad con la que se
compiló cada guía, para que el margen ancho quede del lado del anillado; inserta blancas donde haga falta y avisa en
qué páginas. `--saltear 1` omite la página i en blanco (o la portada original) de cada guía. Verificá el resultado con
`pdftotext -f N -l N` en las páginas de unión y con `revisar_pdf.sh`.

## 7. Entregar
Decile al usuario la ruta del PDF, la cantidad de páginas, qué cubre cada parte, el resultado de la revisión
(preguntas agregadas, respuestas cambiadas, conflictos entre fuentes y qué se recomendó), qué respuestas quedaron
dudosas y qué no se pudo leer o verificar. Dejá las fuentes `.tex` junto al PDF para poder regenerarlo. No hagas
commit salvo que lo pida.
