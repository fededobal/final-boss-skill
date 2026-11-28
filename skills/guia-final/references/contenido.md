# Cómo escribir el contenido de la guía

## 1. Leer los finales antes que nada
Los finales definen qué estudiar y cómo. Buscá también **exámenes de promoción y cuestionarios de Moodle**: los de
Moodle suelen traer “La respuesta correcta es…” (respuesta oficial) y los de promoción, corrección docente con
puntaje. No son el final, pero los arma la misma cátedra y son la mejor evidencia de cómo lee las afirmaciones.

**Volcá todo a notas mientras leés** (en `auditoria/` del proyecto, no en el scratchpad): `notas_finales.md` con la
transcripción **textual y completa** de cada pregunta (enunciado, incisos, opciones, código, figura descripta) y de
quién es cada marca, y `notas_teoria.md` con las claves de cita (`[T25-08 d49]`). Si el contexto se compacta, no se
pierde nada; la guía se escribe desde las notas y la revisión arma su inventario (`auditoria/inventario.tsv`, ver
`revision.md`) desde ellas, sin volver a abrir los exámenes. Anotá ya para cada pregunta una frase textual y
distintiva del enunciado: es la columna `frase` del inventario.

Si son fotos o PDFs escaneados (`pdftotext` devuelve casi nada), leerlos
con Read de a 15–20 páginas (`pages: "1-16"`). Anotar para cada examen: fecha (o “s/f A”, “s/f B” si no tiene),
número de pregunta, enunciado, opciones y **qué marca tiene la foto y de quién**:

- **Corrección docente** (tinta de otro color, “−0,5”, “1”, tilde o cruz del corrector, notas tipo “según el JTP…”):
  **es fuente de verdad**, igual que las teorías y los libros, cuando la corrección es clara. Si choca con la teoría o
  el libro, la guía muestra las dos, marca `\dudosa` y recomienda qué contestar (ver `revision.md`).
- **Marca del alumno** sin corrección: no es fuente de verdad. Si contradice la teoría, decirlo explícitamente.
- **Corrección ambigua** (no se distingue la tinta, una tilde sin puntaje): anotala como “dudosa” en las notas y que la
  mire el modelo de la sesión con un recorte en alta resolución; no la cuentes como fuente de verdad hasta resolverla.
- Páginas de otra materia mezcladas en el PDF: ignorarlas y avisar.
- Para leer letra chica o distinguir tintas, recortá en alta resolución:
  `pdftoppm -r 250 -f N -l N -x X -y Y -W W -H H -png entrada.pdf recorte` y miralo con Read. Las tintas
  ayudan a saber quién marcó (en OO2 el docente corregía en verde o violeta con puntaje, “9,6p”, “falta”; el
  alumno usaba resaltador o lápiz).

Con eso, armar:
- **Formato**: multiple choice, V/F justificado, desarrollo, código; cantidad de consignas; puntaje (¿resta?).
  Formatos vistos: escala “Totalmente / Parcialmente / En desacuerdo” con justificación y corrección del código;
  “evaluar un diseño ajeno”, casi siempre con **un error plantado** (un patrón que no es lo que dice, una clase
  abstracta vacía, firmas que no coinciden, una referencia nula); “seleccioná todas (y solo esas)”.
- **Puntaje parcial** en “seleccioná todas”: si hay una corrección con puntaje por opción, compará cuánto costó
  omitir una correcta y cuánto marcar una falsa (en OO2: omitir costó 1/5 del ejercicio y marcar una falsa,
  alrededor de 1/3, así que ante la duda conviene no marcar). Si es una sola muestra, decilo.
- **Frecuencia por tema**: en cuántos finales aparece cada tema (sirve para repartir páginas).
- **Lectura de los verbos**: buscar pares de preguntas con corrección docente que muestren si “puede” se lee como
  “es posible (al menos un caso)” o como “puede ser y puede no ser” (si algo ocurre siempre, “puede” es falso).
  En DBD (UNLP) los profesores usan la segunda lectura; en OO2 (UNLP), la primera. No asumir: verificar con los
  finales y, si no hay evidencia, preguntarle al usuario.

## 2. Repartir las páginas según las prioridades del usuario
Preguntar (o inferir de lo que dijo) qué temas quiere dominar y cuáles prefiere dejar en blanco. Un reparto que
funcionó para 35 páginas con un tema prioritario:

| Parte | Páginas |
|---|---|
| Índice + estrategia de examen | 3 |
| Tema prioritario (teoría completa con diagramas + matriz/tabla de trampas) | 15–18 |
| Temas secundarios (lo esencial) | 6–8 |
| Temas que el usuario no va a estudiar: resumen mínimo + **preguntas regalo** | 2 |
| Finales resueltos (tablas compactas) | 5–6 |
| Repaso de último momento | 1 |

**Preguntas regalo**: preguntas que se repiten casi idénticas y se contestan sin estudiar el tema (por ejemplo,
“entrada de bitácora con solo valor nuevo ⇒ modificación diferida”). Tabla de dos columnas: “Si preguntan…” /
“Respondé”. Ver `assets/ejemplo-capitulo-regalos.tex`.

## 3. Capítulo de estrategia (siempre primero)
- Formato real del examen y cómo se puntúa.
- Si hay puntaje negativo: tabla de valor esperado según cuántas opciones quedan (con +1/−0,5: 2 opciones +0,25,
  3 opciones 0, 4 o más negativo ⇒ en blanco).
- Cómo lee la cátedra los verbos (con la evidencia encontrada).
- Opciones de cierre: “todas”, “algunas / hay más de una”, “ninguna”, “no hay datos suficientes”.
- Método para cada consigna (ubicar el contexto, subrayar el verbo, evaluar cada opción por separado, recién
  después el cierre).
- Si hay consignas de evaluar un diseño o código ajeno: “buscá el error plantado” y la lista de errores típicos que
  aparecieron en los finales.

## 4. Capítulos de teoría
Por cada tema:
- Caja `defi` con la definición casi textual de la fuente principal, con cita.
- Diagramas: muchos, simples y en gris (ver “Diagramas y gráficos” más abajo).
- Tabla de decisión cuando hay casos (por ejemplo, “¿qué solución vale según la cobertura?”).
- Caja `trampa` al final de cada tema, con cómo apareció en los finales (citando cada final).
- Si dos fuentes no coinciden (libro vs. teoría, o la foto de un final vs. el libro), caja `nota`
  “Diferencia entre fuentes” y qué conviene responder.

### Ejemplos de la teoría: textuales, nunca solo citados
El usuario estudia **solo con la guía impresa**: no va a abrir la diapositiva para ver “el ejemplo de la teoría”.
Una guía que dice “como en el ejemplo de la d. 14” o “ver el ejemplo integrador” sin ponerlo es un error (pasó en
una guía y el usuario lo marcó). Cada vez que la guía use o mencione un ejemplo de la teoría o del libro, ponelo
**entero y chiquito**: el enunciado o requerimiento, los datos (esquema de tablas, IP y máscaras, clases), el código
o la consulta completos (antes y después, si es un refactoring o una transformación), el resultado si la fuente lo
muestra y el diagrama. Para que no sume páginas: código y tablas en `\scriptsize`, varios ejemplos cortos en
`multicols{2}`, diagramas chicos con `\encaja`. Si la teoría usa un ejemplo para un concepto que se toma en los
finales, va aunque la guía no lo haya mencionado. Antes de compilar, buscá en las fuentes “ejemplo”, “ver d.”,
“como en la teoría” y nombres de ejemplos para encontrar los que quedaron solo citados.

Si la materia tiene “modelos” o “niveles” (conceptual/lógico/físico, capas, etc.), agregar una **matriz “¿qué existe
en cada uno?”**: muchas preguntas trampa preguntan por un elemento en el nivel donde ya no existe. Ver
`assets/ejemplo-capitulo-matriz.tex`.

### Diagramas y gráficos (lo más valioso de la guía)
Lo que más se pide de una guía es “muchos diagramas, no solo texto”. Un diagrama bien
elegido se entiende de un vistazo en la mañana del examen y se recuerda mejor que un párrafo; por eso los diagramas
son lo último que se recorta y lo primero que se agrega donde el tema cuesta.

**Dónde poner más: en los temas difíciles de entender.** No repartas los diagramas parejo. Detectá los temas difíciles
con evidencia: los que más errores muestran las fotos de los finales, los conceptos abstractos (inversión de control,
caja blanca/negra, transacciones concurrentes, dependencias funcionales), los mecanismos que ocurren en el tiempo
(quién llama a quién, transiciones de estado, recuperación con bitácora) y los pares de conceptos que se confunden
(State/Strategy, Decorator/Adapter/Proxy, stub/mock). Cada uno de esos merece **al menos un diagrama propio**, aunque
sea de un tema secundario, y a veces dos: la estructura y el mecanismo.

**Elegí el tipo de diagrama según lo que hay que entender:**

| Qué hay que entender | Diagrama |
|---|---|
| Estructura (qué clases o entidades hay y cómo se relacionan) | UML de clases o ER con todos los participantes, nombres de rol y multiplicidades |
| Mecanismo o flujo (quién llama a quién, en qué orden) | Cajas con flechas numeradas o diagrama de secuencia; verbo sobre cada flecha (“llama”, “configura”, “verifica”) |
| Instancias en ejecución (anidamiento, árbol, cadena) | Diagrama de objetos (p. ej. `:Scroll → :Border → :TextView` para Decorator) |
| Estados y transiciones | Estados como cajas y transiciones con el evento sobre la flecha |
| Dos conceptos que se confunden | Los dos dibujados con la misma disposición, uno al lado del otro, más una tabla de diferencias |
| Antes y después (refactoring, normalización) | Código o esquema “antes” → flecha con el nombre de la transformación → “después” |
| Roles e interacción (test doubles: SUT, dependencia, entradas y salidas indirectas) | Un panel por variante, misma disposición, con lo que cambia resaltado |
| Ciclos y procesos (TDD, ciclo de vida) | Ciclo de nodos con flechas curvas |
| Datos sobre los finales (temas más preguntados) | Gráfico de barras horizontal en grises |

**Reglas para que sirvan impresos en blanco y negro:**
- Una idea por diagrama. Si necesita leyenda larga, partilo en dos.
- Diferenciá con forma, no con color: línea llena, punteada o gruesa; relleno gris claro o blanco; flechas distintas.
- Texto legible impreso (nada más chico que `\scriptsize`) y etiquetas cortas sobre las flechas.
- Al lado o debajo, una o dos líneas que digan qué mirar (“la superclase llama a la subclase: inversión de control”)
  y la cita de la fuente del diagrama.
- Usá los nombres y ejemplos de la cátedra (los de sus diapositivas y sus finales), no ejemplos genéricos inventados.
- En los finales resueltos, si la consigna pide un diagrama (diseño corregido, solución con un patrón), dibujalo:
  es lo que se espera en el examen.

**Revisión:** además de los mosaicos, mirá en grande (110–130 dpi) cada diagrama de un tema difícil: es donde más
se superponen etiquetas y cajas, y donde un error cuesta más.

## 5. Citas
Todo dato lleva fuente: libro con página impresa (calcular el desfase con el PDF; en ebooks reformateados el desfase
**no es constante**: citá con la paginación de la edición impresa que usa la cátedra en sus diapositivas, verificada
con 2 o 3 páginas que citen las slides, y aclaralo en la leyenda de citas), teoría con archivo y diapositiva,
final con fecha y número de pregunta. Para extraer texto con marcas: `scripts/extraer_texto.sh`. Leer **toda** la
bibliografía relevante antes de escribir; no completar con conocimiento general sin decirlo.

## 6. Finales resueltos
**Todas las preguntas, no una selección.** La guía tiene que reemplazar a la carpeta de finales: transcribí cada
pregunta de cada final, examen de promoción, teórico o cuestionario disponible (en el repo y en el Drive), con
enunciado, opciones, respuesta y por qué. Las idénticas van una vez con todas las fechas; los enunciados de los
ejercicios, textuales (con su código, topología o esquema), no resumidos. Para que entren: V/F y multiple choice en
`multicols{2}` con `\footnotesize`, opciones en una línea separadas por “·”, respuesta en recuadro y justificación de
una línea con cita. Si el límite de páginas aprieta, se compacta el formato antes que sacar preguntas.

Tablas `longtable` de tres columnas (pregunta y opciones abreviadas · respuesta en recuadro · por qué con cita),
agrupadas por tema, con las variantes de una misma pregunta juntas (“cambia una palabra y cambia la respuesta”).
Marcar `\dudosa` cuando depende de la interpretación y explicar qué conviene elegir; si ninguna opción encaja con la
teoría y hay puntaje negativo, recomendar dejarla en blanco. Si el examen es de desarrollo, resolver con la respuesta
que se escribiría en el examen (definición + razón + ejemplo corto).

Cerrá el capítulo de finales con una sección **“Respuestas dudosas o que contradicen la teoría”** (tabla
Dónde | Problema): es lo que el usuario revisa primero.

## 7. Repaso de último momento
Una página: tabla de dos columnas con una línea por concepto clave del tema prioritario y los secundarios.
