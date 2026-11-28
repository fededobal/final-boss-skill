# Final Boss
## _El jefe de los finales_, sí

Plugin de [Claude Code](https://claude.com/claude-code) para preparar finales universitarios. Su skill `guia-final`
arma una **guía de estudio en PDF** (LaTeX, pensada para imprimir en blanco y negro, doble faz y anillada) a partir
del material de la cátedra: teorías, libros y finales anteriores.

La guía no resume la teoría sin más: se orienta a cómo se pregunta en los finales de esa cátedra.

- Teoría por tema, en orden de prioridad, con citas a la diapositiva o la página del libro y muchos diagramas.
- **Todos** los finales, parciales y cuestionarios anteriores resueltos, pregunta por pregunta, con el porqué y la cita.
- Trampas que se repiten, preguntas regalo y una página de repaso de último momento.
- Una revisión final: verifica que estén todas las evaluaciones y que nada contradiga las fuentes de verdad
  (teorías, libros y finales con corrección docente).
- Une varias guías en un solo anillado, con las portadas del lado derecho.

Está escrita en castellano rioplatense y probada con materias de la Facultad de Informática de la UNLP, pero sirve
para cualquier materia que tenga teorías y finales anteriores.

## Instalación

En Claude Code:

```
/plugin marketplace add fededobal/final-boss-skill
/plugin install final-boss@final-boss-skill
```

Para actualizar a la última versión:

```
/plugin marketplace update final-boss-skill
```

## Uso

Abrí Claude Code en la carpeta de la materia (donde tengas las teorías, los finales, etc.) y pedí:

> haceme la guía para el final

La skill explora la carpeta y te hace un cuestionario corto con opciones: dónde está el material, la fecha del
final, cuántas páginas querés y qué temas priorizar. Después lee todo, escribe la guía, la compila y la revisa.
También podés invocarla directamente con `/final-boss:guia-final`.

Otros pedidos que entiende:

- «revisá la guía»: solo la revisión de una guía que ya existe (cobertura de finales y fidelidad a las fuentes).
- «uní las guías de X e Y para imprimir»: un solo anillado con portadas.

## Requisitos

| Para | Necesitás |
|---|---|
| Compilar la guía | XeLaTeX (MacTeX o TeX Live) |
| Leer y revisar PDF | poppler (`brew install poppler`) y Python 3 |
| Convertir pptx/docx a PDF | LibreOffice (`brew install --cask libreoffice`) |
| Bajar carpetas de Google Drive (opcional) | `pipx` (usa `gdown`) |

**Fuentes tipográficas:** el preámbulo usa Charter, Avenir Next y Menlo, que vienen con macOS. En Windows o Linux,
cambiá las líneas `\setmainfont`, `\setsansfont` y `\setmonofont` de `skills/guia-final/assets/preambulo.tex` por
fuentes que tengas instaladas (por ejemplo, TeX Gyre Schola, TeX Gyre Heros y DejaVu Sans Mono), o pedile a Claude
que lo adapte.

## Qué hay adentro

```
skills/guia-final/
├── SKILL.md          # el flujo completo: cuestionario → material → lectura → guía → revisión → anillado
├── references/       # cuestionario, cómo escribir el contenido, LaTeX y revisión
├── scripts/          # descarga y conversión, extracción de texto, chequeo de cobertura y citas, mosaicos, anillado
└── assets/           # preámbulo LaTeX, portadas y capítulos de ejemplo
```
