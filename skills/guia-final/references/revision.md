# Revisión de la guía: cobertura, fidelidad y maqueta

El usuario estudia **solo con la guía impresa**. La revisión responde tres preguntas:
- **A. Cobertura**: ¿puede practicar todas las evaluaciones desde la guía?
- **B. Fidelidad**: ¿algo de la guía contradice las fuentes de verdad?
- **C. Maqueta**: ¿se lee bien impresa?

Principio de economía: **primero lo mecánico (scripts, sin modelo), después el modelo, solo sobre lo que el script
marcó o no puede decidir.** Nadie relee un examen escaneado ni busca a mano en las fuentes si un script ya lo dejó a mano.

## Fuentes de verdad
1. **Teorías de la cátedra** (diapositivas, apuntes oficiales).
2. **Libros** de la bibliografía.
3. **Evaluaciones con corrección docente clara**: tinta o puntaje del corrector, “−0,5”, tilde o cruz del corrector,
   respuestas oficiales de Moodle (“La respuesta correcta es…”) o de exámenes de promoción corregidos.

**No son fuente de verdad**: marcas del alumno sin corregir, resoluciones de compañeros, respuestas sin corrección
y el conocimiento general sin cita. Si la guía apoya una respuesta solo en eso, hay que buscarle respaldo en 1–3.

**Si dos fuentes de verdad chocan** (la corrección docente dice X y la teoría o el libro dicen Y): la guía muestra las
dos con cita, marca `\dudosa`, recomienda qué contestar (por defecto, lo que corrige la cátedra, porque es lo que
cuenta en el examen, salvo que la corrección sea ambigua) y la lleva a la tabla de respuestas dudosas.

## 0. Preparación (una sola vez; se reutiliza en cada ronda y en revisiones futuras)
Todo va en `auditoria/` del proyecto de la materia, no en el scratchpad, para no rehacerlo:
- `auditoria/fuentes/`: texto de teorías y libros con marcas de página (`scripts/extraer_texto.sh`). Si ya existe, no
  lo regeneres.
- `auditoria/inventario.tsv`: una fila por pregunta de cada evaluación (finales, parciales, promoción, teóricos,
  cuestionarios), con encabezado y al menos `examen`, `n`, `frase` (4–10 palabras textuales y distintivas del
  enunciado, sin fórmulas ni código), más `de_quien` (docente/oficial/alumno/sin marca) y `respuesta_correccion`.
  **Sale de las notas del paso 3** (`notas_finales.md`): si se transcribió bien, no hace falta volver a abrir ningún
  examen. Si la guía ya existía y no hay notas, armalo con subagentes (tabla de modelos abajo), de a 1–3 exámenes
  por agente.
- `auditoria/claves.json`: cómo se traduce cada cita de la guía a una página de `fuentes/` (formato en
  `scripts/citas.py`). Probalo y corregí las reglas hasta que `RESUMEN.md` no tenga errores de “no hay archivo”.
- `auditoria/instrucciones.md`: instructivo común para todos los subagentes (fuentes de verdad, formato de cita de la
  guía, reglas de edición, cómo compilar, formato del reporte). Cada prompt de agente queda en tres líneas: “Leé
  `auditoria/instrucciones.md`. Rol: X. Alcance: archivos Y.” Así el contexto común se escribe una vez.
- Respaldo: copiá las fuentes `.tex` a `auditoria/pre-revision/` (sirve para comparar y para las rondas siguientes).

## A. Cobertura: que se pueda practicar todo desde la guía
1. **Mecánico**: `python3 scripts/cobertura.py auditoria/inventario.tsv fuente/*.tex` lista cada pregunta como OK,
   PARCIAL o FALTA y todas las `\dudosa`. Solo las PARCIAL se miran a mano (¿está con otra redacción o falta un
   inciso?).
2. **Las que faltan** se agregan desde la transcripción de las notas, donde corresponde por tema y con el formato de
   sus vecinas, respondidas según las fuentes de verdad y con cita. Si falta un examen entero, va primero en el reporte.
3. **Bien insertadas.** Un agente por capítulo de evaluaciones lee el capítulo (no los exámenes) y controla en cada pregunta:
   - el enunciado está **textual y completo**: cada inciso, todas las opciones, el código, la topología, el esquema o la
     figura que traía el examen. Un “ver el final de mayo” o un enunciado resumido no sirve para practicar;
   - tiene **respuesta**, **por qué** en una o dos líneas y **cita** a una fuente de verdad;
   - la consigna **no delata la respuesta** (la respuesta va aparte: columna, recuadro o `\resp`);
   - las idénticas aparecen una vez con todas las fechas, y las variantes, juntas;
   - si el examen pedía un diagrama o un diseño, la respuesta lo dibuja;
   - si la guía está ordenada por sesiones: cada pregunta está en la sesión de su tema más avanzado (nunca pregunta
     algo que se lee después) y ninguna respuesta remite a una página posterior.
   Solo si a la nota le falta un dato (una figura, una opción), se reabre esa página del examen, y nada más que esa.
4. **Dudosas**: cada `\dudosa` que lista el script tiene su fila en la tabla “Respuestas dudosas o que contradicen la
   teoría”, y viceversa.

## B. Fidelidad: que nada contradiga las fuentes de verdad
1. **Mecánico**: `python3 scripts/citas.py auditoria/claves.json auditoria/revision/citas fuente/*.tex`. Deja un
   archivo por capítulo con cada página citada (su texto) y las líneas de la guía que la citan, y `RESUMEN.md` con las
   citas que apuntan a una página inexistente (error seguro, se corrige sin discutir).
2. **Verificadores** (solo lectura, uno por grupo de capítulos, archivos distintos para cada uno). Con el paquete de
   citas y el capítulo:
   - ¿la página citada respalda la afirmación? (dato, definición, ejemplo, diagrama, cardinalidad, código);
   - afirmaciones centrales **sin cita** (cajas `defi`, `clave`, `trampa`, tablas de decisión): buscarlas en `fuentes/`
     con `grep` y proponer la cita, o marcarlas si ninguna fuente las respalda;
   - en las evaluaciones, cada respuesta contra las tres fuentes de verdad: si coincide con la corrección docente, si
     la teoría la respalda; la misma pregunta con respuestas distintas en dos lugares; justificaciones que no
     justifican; diferencias entre libro y teoría que la guía no muestra;
   - ejemplos de la teoría solo citados (“ver d. 14”, “como en la teoría”): el ejemplo tiene que estar textual.
   Entregan **solo problemas**, ordenados por gravedad, cada uno con:
   `archivo:línea · fragmento textual exacto (corto, único, copiable para un Edit) · reemplazo exacto en LaTeX ·
   evidencia (fuente, página, cita ≤25 palabras) · confianza (alta/media)`. Nada de estilo. Si un capítulo está
   bien, una línea que lo diga.
3. **Corrección**: un agente aplica los de confianza alta con `Edit` (cadenas chicas y únicas, nunca `Write` del
   archivo entero). **Todo cambio de respuesta** de una evaluación y todo problema de confianza media lo decide el
   orquestador releyendo la página de la fuente (un verificador ya cambió mal una respuesta de IPv6). Cada cambio va
   al reporte: dónde · antes → después · cita.
4. Volvé a correr `cobertura.py` y `citas.py`: no tiene que aparecer nada nuevo.

## C. Maqueta
1. Compilá y corré `bash scripts/desbordes_por_capitulo.sh cap*.tex` (si el proyecto tiene su propio script de
   compilación o de legibilidad, usá ese).
2. `bash scripts/revisar_pdf.sh guia.pdf <dir> 9 50` lista primero las páginas casi vacías, sin mirar imágenes. Después
   mirá los mosaicos (de eso se encarga un agente Sonnet). **En las rondas siguientes, solo las páginas de los capítulos
   que cambiaron** (argumentos `primera` y `ultima`).
3. Diagramas de los temas difíciles: en grande (110–130 dpi), solo los nuevos o los que se tocaron.

## Reparto entre modelos (lo más barato que da el mismo resultado)
| Tarea | Modelo |
|---|---|
| Transcribir exámenes con texto (md, PDF con texto), armar el inventario, buscar en `fuentes/` y devolver fragmentos con página | `haiku` |
| Transcribir fotos o escaneos (marcando las tintas dudosas), verificar, corregir, revisar mosaicos | `sonnet` |
| Decidir respuestas dudosas o en conflicto entre fuentes, aprobar cambios de respuesta, leer recortes de tintas ambiguas | modelo de la sesión |

- Haiku no edita ni lanza agentes: devuelve tablas. Lo que devuelve, lo verifica quien lo pidió.
- No más de **3 agentes de primer nivel a la vez** si cada uno abre Haiku (hasta 2 cada uno): el tope es de 20
  subagentes simultáneos, y con más en paralelo algunos se quedan sin Haiku.
- Reportes cortos y en archivo (`auditoria/revision/<agente>.md`): el orquestador lee el resumen y la lista de
  problemas, no las transcripciones.

## Rondas y cuándo parar
- **Primera ronda**: completa (A, B y C sobre toda la guía).
- **Siguientes**: solo sobre los capítulos que cambiaron (`diff -rq auditoria/pre-revision fuente`).
- **Se termina** cuando una ronda no encuentra problemas de confianza alta y `cobertura.py` da 0 FALTA.

## Reporte al usuario
Qué se revisó y qué no (por ejemplo, un libro que no está en `fuentes/`), preguntas agregadas, respuestas cambiadas
(antes → después, con cita), conflictos entre fuentes y qué se recomendó, citas corregidas, páginas antes y después.
