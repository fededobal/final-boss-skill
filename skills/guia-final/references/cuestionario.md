# Cuestionario inicial

El usuario solo abre la carpeta del proyecto y pide la guía. Todo lo demás se pregunta con `AskUserQuestion`.

## Límites de la herramienta (diseñá las rondas con esto en mente)
- Hasta **4 preguntas por llamada** y entre **2 y 4 opciones por pregunta**. “Otro” (texto libre) se agrega solo:
  no lo pongas como opción. Sirve para pegar links de Drive, rutas o fechas.
- `header`: 12 caracteres como máximo (“Teorías”, “Finales”, “Páginas”).
- Cada pregunta tiene que entenderse sola: nombrá lo que encontraste (“Encontré 12 PDF en `teorias/`…”).
- Opción recomendada primero, con “(Recomendado)” al final del label.
- `multiSelect: true` cuando las opciones no se excluyen (fuentes de material, temas).

## 0. Exploración previa (sin preguntar)
```bash
ls -la; cat README.md CLAUDE.md 2>/dev/null | head -80
find . -type f \( -iname '*.pdf' -o -iname '*.pptx' -o -iname '*.ppt' -o -iname '*.docx' -o -iname '*.jpg' \
  -o -iname '*.jpeg' -o -iname '*.png' -o -iname '*.md' \) -not -path './.git/*' | head -200
grep -rhoE 'https://drive\.google\.com/[^ )>"]+' --include='*.md' . 2>/dev/null | sort -u
cat .gitignore 2>/dev/null; git remote -v 2>/dev/null
```
Clasificá lo encontrado: teorías (diapositivas de la cátedra), teóricos (apuntes o transcripciones de clases,
grabaciones), bibliografía, finales (fotos o PDF), cuestionarios Moodle o de promoción, prácticas, guías anteriores.
Deducí el nombre de la materia del nombre de la carpeta, el README o los PDF. Guardá el inventario en el scratchpad.

## Ronda 1 — Material (4 preguntas)
1. **Teorías** (`Teorías`, multiSelect): “¿De dónde saco las teorías (diapositivas de la cátedra)?”
   Opciones: la carpeta local encontrada (con cantidad de archivos) · “Carpeta de Google Drive (pegá el link en
   Otro)” · “Ya están todas en el repo, en otra carpeta” · “No hay teorías”.
2. **Teóricos y apuntes** (`Teóricos`, multiSelect): “¿Hay teóricos, apuntes de clase o grabaciones?”
   Opciones: lo encontrado · “Apuntes míos en el repo” · “Grabaciones o transcripciones” · “No hay”.
3. **Finales anteriores** (`Finales`, multiSelect): “¿Dónde están los finales anteriores?”
   Opciones: lo encontrado (“14 fotos en `finales/`”) · “Drive (link en Otro)” · “Cuestionarios Moodle o de
   promoción con respuesta oficial” · “No tengo finales”.
4. **Bibliografía** (`Libros`, multiSelect): “¿Qué bibliografía uso para citar?”
   Opciones: los libros encontrados · “Solo las teorías, sin libro” · “Un libro que todavía no está (pasame ruta o
   link en Otro)”.

## Ronda 2 — Marcas y vigencia (0–2 preguntas; si no aplica ninguna, salteala)
Las fuentes de verdad **no se preguntan**: están acordadas (teorías, libros y evaluaciones con corrección docente
clara; ver `SKILL.md`).
1. **Marcas en los finales** (`Marcas`, solo si hay fotos con marcas): “Las marcas (tildes, cruces, círculos) en
   las fotos de los finales, ¿de quién son?” Opciones: “Corrección docente” · “Del alumno, sin corregir” · “Mezcla:
   distinguilas vos” · “No sé”.
2. **Material de otro año** (`Vigencia`, solo si hay material de varios años o comisiones): “¿Qué material vale?”
   Opciones: “Solo el último año (Recomendado)” · “Todo, marcando lo viejo” · “Otro criterio (Otro)”.

Cómo lee la cátedra “puede” **no se pregunta**: se verifica con evidencia de los finales (ver `contenido.md`).

## Ronda 3 — Examen y formato (4 preguntas)
1. **Fecha** (`Fecha`): “¿Cuándo es el final?” Opciones: “Escribila en Otro” · “Todavía no sé”. Si falta poco,
   ajustá el alcance y avisalo.
2. **Formato del examen** (`Examen`): “¿Cómo es el final?” Opciones: “Inferirlo de los finales (Recomendado)” ·
   “Multiple choice” · “Desarrollo / preguntas abiertas” · “Práctico con ejercicios”.
3. **Páginas** (`Páginas`): “¿Cuántas páginas como máximo?” Opciones: “30 (Recomendado)” · “20” · “40” ·
   (Otro para otro número).
4. **Ejercicios resueltos** (`Resueltos`): “¿Resuelvo los finales anteriores dentro de la guía?” Opciones: “Sí, todos,
   agrupados por tema (Recomendado)” · “Solo los dudosos” · “No, solo teoría”.

## Ronda 4 — Prioridades (después de hojear el material)
Hojeá los índices de las teorías y los finales (no leas todo todavía) y armá la lista de temas reales, con cuántas
veces aparece cada uno en los finales. Agrupá en 4 opciones por pregunta como máximo; si hay más temas, usá dos
preguntas por bloque (“Temas 1–4”, “Temas 5–8”).
1. **Dominar** (`Dominar`, multiSelect): “¿Qué temas querés dominar? (entre paréntesis, apariciones en finales)”.
2. **En blanco** (`En blanco`, multiSelect): “¿Cuáles vas a dejar en blanco? Van con resumen mínimo y preguntas
   regalo.” Incluí “Ninguno” como opción.

## Ronda 5 — Salida (2–4 preguntas)
1. **Ubicación** (`Carpeta`): “¿Dónde guardo la guía?” Opciones: “`guia-final/` en la raíz del proyecto
   (Recomendado)” · “Otra carpeta (Otro)”.
2. **Git** (`Gitignore`): “¿La carpeta de la guía va al `.gitignore`?” Opciones: “Sí, ignorar las fuentes y
   versionar solo el PDF (Recomendado)” · “Sí, ignorar todo” · “No, versionar todo”.
3. **Anillado** (`Anillado`): “¿Imprimís esta guía sola o junto con otras?” Opciones: “Sola (Recomendado)” · “Unida
   a otras guías (decime cuáles en Otro)”.

## Al terminar
Resumí en 5–8 líneas: materia, fecha, material, páginas, temas prioritarios y en blanco, carpeta
de salida. Después empezá el paso 2 de `SKILL.md` sin pedir otra confirmación. Si una respuesta deja un hueco que
bloquea el trabajo (un link de Drive que no abre, una carpeta vacía), hacé una pregunta puntual con
`AskUserQuestion`; no vuelvas a hacer el cuestionario entero.
