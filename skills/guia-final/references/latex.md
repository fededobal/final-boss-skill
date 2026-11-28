# LaTeX para las guías: estructura, macros y problemas conocidos

## Estructura de la carpeta fuente
```
fuente/
├── guia.tex          # principal: define \MateriaCorta y \MateriaLarga, \input{preambulo}, \input de cada capítulo
├── preambulo.tex     # copia de assets/preambulo.tex
├── portadas.tex      # adaptado de assets/portadas-ejemplo.tex
└── capNN-tema.tex    # un archivo por capítulo
```

`guia.tex` típico (la página i en blanco existe para que, al anillar, la portada la reemplace y el
índice quede en el dorso de la portada):
```latex
\newcommand{\MateriaCorta}{DBD}
\newcommand{\MateriaLarga}{Diseño de Bases de Datos}
\input{preambulo}
\begin{document}
\frontmatter
\thispagestyle{empty}\null\clearpage      % página i: la reemplaza la portada
\input{cap00-indice}                      % página ii: índice (debe entrar en una página)
\cleardoublepage
\mainmatter
\input{cap01-estrategia}
...
\end{document}
```

Índice en dos columnas con subsecciones, compacto (`cap00-indice.tex`):
```latex
\renewcommand{\contentsname}{Contenido}
\begingroup\footnotesize\setcounter{tocdepth}{2}\setlength{\columnsep}{7mm}
\begin{multicols}{2}\tableofcontents\end{multicols}
\endgroup
```

Compilar dos veces con `xelatex -interaction=nonstopmode guia.tex` (la segunda arma el índice).
Fuentes del preámbulo (macOS): Charter (texto), Avenir Next (títulos), Menlo (código).

## Lo que ya resuelve el preámbulo
- Doble faz (`twoside`), margen interno 23 mm y externo 14 mm, 10 pt: buena densidad para 20–40 páginas.
- `\titleclass{\chapter}{straight}`: los capítulos **no** empiezan página nueva (ahorra papel).
- Cajas: `defi` (definición), `clave` (idea clave), `trampa` (trampa de examen), `ejemplo`, `nota`,
  `pregunta` + `\resp{}` (final resuelto en caja).
- Citas: `\lib{247}`, `\teo{3\_1}{14}`, `\fin{jun-2025 \#4}`; `\dudosa` marca respuestas discutibles.
  Cambiá el texto de esas macros si la materia usa otras fuentes (p. ej. GoF, Fowler).
- Estilos TikZ para ER (`entidad`, `relacion`, `atr`, `idf`, `comp`, `card`) y `\atrib`.
- `\encaja{...}`: achica un diagrama o tabla **solo si** no entra en el ancho.
- Escala de grises `g05`…`g80` para imprimir en blanco y negro.

## Paquetes que pueden faltar (TeX Live “basic”)
`tlmgr install` falla sin permisos de administrador. Usar el árbol de usuario:
```bash
tlmgr init-usertree; tlmgr --usermode install enumitem multirow
```
Comprobar con `kpsewhich enumitem.sty`.

## Problemas que aparecieron y su solución
| Síntoma | Causa | Solución |
|---|---|---|
| `No shape named 'h-1' is known` | nombre de nodo TikZ con decimales (`h\x` con `\x=-1.6`) | usar `[count=\i]` en el `\foreach` y nombrar con `\i` |
| `Illegal parameter number` | `\newcommand` con `#1` dentro del argumento de `\encaja{}` | definir el macro **antes**, fuera de `\encaja` |
| `\sffamily invalid in math mode` | una cita `\teo{}` dentro de `\[ … \]` | envolver en `\text{\teo{…}}` |
| `Display math should end with $$` | `\no` u `\ok` (que usan `$…$`) dentro de una fórmula | usar `\times` / `\checkmark` directamente |
| línea de `\texttt` que se sale del margen | el código no se corta | partir en dos `\texttt{}` con `\\`, o bloque aparte |
| fórmula larga que se sale | `$…$` en el texto | pasarla a `\[ … \]` |
| `longtable` mal partida | `longtable` dentro de `center` | sacar el `center`; usar `{\small … }` |
| tabla de 2 páginas desbordada (`Overfull \vbox`) | `tabularx` no se parte | `longtable` con `\endhead` |
| números “10.1.Título” pegados en el índice | ancho de número chico | ya está parcheado en el preámbulo (`\l@section`, `\l@subsection`) |
| texto de un párrafo nuevo queda centrado | se escribió antes de `\end{center}` | cerrar `center` después de la figura |
| `>{\raggedright}p{..}` rompe `\\` | última columna con `\raggedright` | agregar `\arraybackslash` |
| `I do not know the key '/tcb/…'` | título de tcolorbox con comas pasado como `title=#1` | `title={#1}` (el preámbulo ya lo hace) |
| un ítem de `\foreach` se parte mal | una `/` dentro de una etiqueta (`{a/b/5}`) | envolver la etiqueta en llaves o evitar la `/` |
| `Not allowed in LR mode` | nodo TikZ con `\\` sin `align=` | agregar `align=center` (o `left`) |
| muchos párrafos con `\texttt` que desbordan | palabras de código que no se cortan | `\emergencystretch=2.5em` (ya en el preámbulo); si no alcanza, bloque de código aparte |
| figura deformada después de “mover” coordenadas | se desplazaron con sed/regex también los `++(dx,dy)` relativos | reescribir el bloque a mano |

## Diagramas TikZ: cómo evitar superposiciones
- Medir antes de ubicar: el ancho útil es ~17 cm. Para filas de cajas, separación ≥ ancho de la caja.
- Etiquetas largas: nodos con `text width` y `align=left`, o ponerlas debajo en vez de al costado.
- Árboles de abstracción u hojas con nombres largos: menos hojas (3) y `font=\scriptsize`.
- Diagramas con texto a la derecha: el texto con `text width=4.5cm` y empezando después del dibujo.
- Elipses anidadas para “niveles” se ven mal: usar rectángulos anidados con la etiqueta arriba a la izquierda.
- Mini-tablas (filas/columnas resaltadas para σ, π, joins): celdas de 1,7 cm o más.
- Si algo apenas no entra: `\encaja{\begin{tikzpicture}…\end{tikzpicture}}`.

## Portadas
**Nada de fondos negros ni rellenos grandes**: la guía se imprime en blanco y negro (una portada con bandas negras
se ve pesada y gasta tinta). Fondo blanco, título negro, decoración en gris claro (≈ 20–30 %), filetes finos.
`assets/portadas-ejemplo.tex` tiene tres portadas reales (general, DBD, OO2) con el mismo diseño: etiqueta
institucional, título grande (Avenir Next Bold 40 pt), raya, subtítulo, fecha, decoración gris arriba a la
derecha, franja “ANTES / DESPUÉS”, cuatro tarjetas de temas, una cita real de la bibliografía y un pie con
las fuentes. Está en coordenadas en mm desde la esquina superior izquierda (`x=1mm,y=-1mm`), con
`remember picture,overlay`: compilar dos veces. Para una materia nueva, copiar el bloque de una portada y
cambiar título, decoración, antes/después, tarjetas, cita y pie. La cita tiene que ser real y con autor
(nunca inventada). La última página del archivo es una blanca para usar de relleno al unir.

## Revisión visual (obligatoria antes de entregar)
```bash
bash scripts/revisar_pdf.sh guia.pdf <scratchpad>/revision 9 50
```
Leer cada `mosaico-N.png` con Read. Buscar: diagramas superpuestos o fuera del margen, títulos de capítulo
solos al pie de una página, páginas casi vacías, tablas cortadas. Para ubicar los desbordes:
```bash
bash scripts/desbordes_por_capitulo.sh cap*.tex
```
