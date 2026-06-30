# SK-DOC-001 — Contraste doctrinal

> **Categoria:** doctrina · **La ejecuta:** GED-DOC-09 · **Fase/Gate:** F5

## Proposito
Reportar la alineacion o tension entre el nucleo exegetico SELLADO y la confesion provista (articulos AoG u otra confesion entregada por el operador), citando el articulo confesional con tag `[DOC:...]`. La skill es un **revisor de alineacion, NO un censor**: produce un reporte, no una correccion de la exegesis. El contraste doctrinal NO fuerza el texto (Regla 8). Caza especialmente la conflacion doctrinal (M7): presentar un distintivo denominacional como el sentido llano del texto.

## Cuando se invoca
Fase F5 (Reflexion teologica), DESPUES de F4 y del sellado en HC2. Opera sobre los datos ya sellados (solo lectura); no los altera. Su reporte de alineacion/tension alimenta el panel de revision de HC4.

## Entradas -> Salidas
- Entradas:
  - Nucleo exegetico sellado (salida de GED-SYN-07, F4) con sus tags de dato comprobable.
  - Corpus confesional provisto por el operador (stub `[DOC:...]`); si esta vacio -> ver Guards.
  - Tiering del corpus (T1/T2/T3) para saber que se esta citando.
- Salidas:
  - Reporte de alineacion/tension por afirmacion del nucleo: estado (`ALINEA` / `TENSION` / `NEUTRO` / `SIN_ARTICULO`), articulo confesional citado `[DOC:...]`, y nota del movimiento.
  - Lista de hallazgos M7 (conflacion doctrinal) detectados, con la afirmacion implicada y su dato comprobable.
  - NINGUNA edicion del nucleo sellado.

## Procedimiento
1. Cargar el nucleo sellado y enumerar sus afirmaciones interpretativas `[INT:...]` con su dato comprobable citado.
2. Cargar el corpus confesional provisto; verificar que cada articulo a citar existe como `[DOC:...]` (si no existe -> `[VERIFICAR]`, Regla 1).
3. Para cada afirmacion del nucleo, buscar el/los articulo(s) confesional(es) relevante(s) y registrar el estado: `ALINEA`, `TENSION`, `NEUTRO` o `SIN_ARTICULO`.
4. Cada estado DEBE citar el articulo con `[DOC:...]` y describir la relacion en una frase; no se emite juicio sin cita confesional.
5. Cazar M7: marcar toda afirmacion donde un distintivo denominacional se este presentando como el sentido llano del texto en vez de como alineacion declarada; registrar afirmacion + dato comprobable.
6. Verificar separacion de procedencia (Regla 4): texto != lexico != comentario != doctrina denominacional != sintesis propia; ningun `[DOC:...]` puede sustituir a `[TXT]/[LEX]/[COM]`.
7. Emitir el reporte. Si hay hallazgos M7, NO corregir aqui: el pipeline se detiene en F7/HC4 y el agente redactor correspondiente resuelve (la skill solo reporta).

## Guards / antifabricacion
- Exige tag `[DOC:...]` verificable para todo juicio de alineacion/tension; articulo inexistente -> `[VERIFICAR]` (Regla 1).
- No inventa articulos confesionales ni doctrina. Si el stub de corpus confesional esta VACIO -> estado `SIN_ARTICULO` y no se emite contraste (no se rellena con conocimiento general; Regla 2).
- No altera los datos sellados (solo lectura) (Regla 6): la skill solo lee y reporta.
- Mantiene separacion de procedencia (Regla 4): doctrina denominacional nunca se mezcla con texto/lexico/comentario.
- Marca la reflexion como tal, no como dato exegetico (Regla 9).
- El contraste no fuerza el texto (Regla 8): reporta alineacion/tension, no reescribe la exegesis.
- Cubre principalmente **M7** (conflacion doctrinal); colabora con M5 (no fabricar citas `[DOC]`) y M9 (no suprimir alternativas legitimas al reportar tension).

## Criterios de aceptacion (checkables)
- [ ] Cada afirmacion del nucleo tiene un estado asignado entre {`ALINEA`, `TENSION`, `NEUTRO`, `SIN_ARTICULO`}.
- [ ] Todo estado distinto de `SIN_ARTICULO` cita exactamente un articulo `[DOC:...]` verificado como existente en el corpus provisto.
- [ ] 0 articulos confesionales inventados; cualquier no verificable quedo marcado `[VERIFICAR]`.
- [ ] El nucleo sellado NO fue modificado (diff vacio sobre los datos comprobables).
- [ ] Todos los hallazgos M7 estan listados con su afirmacion y su dato comprobable citado; ninguno fue "corregido" dentro de esta skill.
- [ ] La salida es un reporte (alineacion/tension + M7); no contiene ediciones de la exegesis.
- [ ] Ningun `[DOC:...]` aparece sustituyendo a `[TXT]/[MOR]/[LEX]/[XREF]/[COM]` (separacion de procedencia intacta).
