# SK-COM-001 — ingesta-y-cita-de-comentarios

> **Categoria:** comentarios · **La ejecuta:** GED-COR-01, GED-COM-06 · **Fase/Gate:** F2–F3

## Proposito
Ingestar comentarios al SSOT de referencia y citarlos correctamente: con tiering de procedencia,
cita textual (palabra por palabra) y tag `[COM]` trazable. Resuelve dos problemas: (a) el comentario fantasma —citar una
obra/pagina que no existe en el corpus provisto (M5)— y (b) la confusion entre la voz del comentarista
y la sintesis propia de GEDEON.

A partir de v1.1, ademas de ingestar y citar, esta skill exige **comparacion CRITICA** entre comentarios:
no basta listar lo que dice cada autor ni emitir citas verbatim correctas. Cuando hay dos o mas comentarios
sobre el mismo locus, la skill debe (a) agrupar por POSTURA; (b) marcar CONVERGENCIAS y DIVERGENCIAS
explicitas; (c) explicar POR QUE divergen (presuposiciones, tradicion, metodo, tier); (d) EVALUAR
criticamente cual lectura tiene mejor apoyo en el texto/contexto; y (e) producir una MATRIZ de comparacion.
El objetivo es alimentar el ENTENDIMIENTO del pasaje, no solo el resumen. La ingesta + cita verbatim es la
materia prima verificada; la confrontacion critica es el producto. Toda evaluacion respeta la disciplina
antifabricacion (las afirmaciones criticas se etiquetan `[INT:...]`, nunca `[COM]`) y no impone postura.

A partir de v1.3, la comparacion debe ser **GENEROSA en amplitud**: el contraste rico es lo que **garantiza
y tensa** las interpretaciones, asi que no basta con dos voces. Cuando el corpus lo permita —y ahora lo
permite: cientos de comentarios por libro— reunir el ESPECTRO de voces pertinentes (idealmente >=3–4
posturas/tradiciones/metodos distintos por punto disputado) en vez de la pareja minima. La materia prima se
obtiene con **SK-BAR-001** (barrido rico: BLOQUE completo de discusion + contexto, no la linea del
versiculo), de modo que cada postura se confronte por su ARGUMENTO, no por una pildora. La discusion es
**NARRATIVA**: cada postura se explica en su propio razonamiento (que dice y por que), no se comprime a una
celda. Amplitud SIN relleno: mas voces solo si son reales y citables; jamas inflar con comentario fantasma.

## Cuando se invoca
- **F2 (GED-COR-01):** al ingestar comentarios provistos por el operador, fichar cada obra al SSOT de
  referencia con su procedencia y tier (T2 secundario/interpretativo; T3 si es homiletico/devocional).
- **F3 (GED-COM-06):** al comparar comentarios, DESPUES de los lentes exegeticos; cada cita debe pasar
  por esta skill antes de entrar al comparador. La comparacion ya no es enumerativa sino CRITICA: agrupa
  posturas, confronta convergencias/divergencias, explica el porque del desacuerdo, evalua el apoyo
  textual y emite la MATRIZ de comparacion (ver Procedimiento, pasos 8–12).

## Entradas -> Salidas
- Entradas:
  - Comentarios provistos por el operador (T2/T3) con metadatos minimos: autor, anio, obra, pagina/locus.
  - Pasaje/locus exegetico bajo estudio (de F1).
  - SSOT de referencia parcial (si ya existe de una corrida previa de F2).
  - Resultados de los lentes exegeticos de F3 (sintactico, historico-cultural, etc.) como criterio para
    evaluar que lectura tiene mejor apoyo en el texto/contexto.
- Salidas:
  - Fichas de corpus al SSOT de referencia: una entrada por obra con `autor / anio / obra / tier / locus`.
  - Citas textuales etiquetadas `[COM:Autor_anio_pPAG]`, cada una marcada como **cita del comentarista**
    (no sintesis propia).
  - Lista de citas que NO se pudieron localizar en el corpus -> marcadas `[VERIFICAR]` y registradas en
    `negative_space`.
  - **Matriz de comparacion critica** (cuando hay >=2 comentarios sobre el locus): filas = posturas/autores,
    columnas = lectura del locus / presuposicion o tradicion / metodo / tier / apoyo en el texto. Cada celda
    factual trazable a `[COM:...]`; cada juicio comparativo (convergencia, divergencia, evaluacion) etiquetado
    `[INT:...]`.
  - **Sintesis de divergencias:** por cada DIVERGENCIA mayor, una nota breve `[INT:...]` que nombra el eje del
    desacuerdo, su causa probable y cual lectura recibe mejor apoyo del texto/contexto (o `[VERIFICAR]` si el
    corpus no permite decidir). El sistema NO impone postura: discierne y expone con su razon.

## Procedimiento
1. **Fichar la obra (F2):** por cada comentario provisto, crear una ficha en el SSOT de referencia con
   `autor`, `anio`, `obra`, `tier` (T2/T3) y `locus` disponible. Sin metadatos minimos -> NO se ficha;
   se devuelve al operador como faltante.
2. **Asignar tier:** T2 = comentario exegetico/interpretativo; T3 = homiletico/devocional. El tier viaja
   con cada cita para que el comparador y el verificador sepan que estan citando.
3. **Localizar el texto textual:** por cada cita a usar, ubicar el texto EXACTO en la obra fichada (pagina/locus).
   Copiar literal entre comillas; sin parafrasear dentro del texto textual. **Usar SK-BAR-001** (barrido rico) para
   recuperar el BLOQUE completo de discusion —no la linea suelta— con su contexto circundante, de modo que la cita
   se entienda dentro del argumento del autor.
4. **Etiquetar procedencia:** asignar `[COM:Autor_anio_pPAG]` a la cita textual. El tag apunta a la ficha
   del SSOT (paso 1); si la ficha no existe, la cita no puede etiquetarse.
5. **Separar voz:** marcar la cita como voz del comentarista. Cualquier conclusion, parafrasis o conexion
   que aporte GEDEON va FUERA de las comillas y se etiqueta `[INT:...]` apuntando a su dato comprobable, no a `[COM]`.
6. **Caza de fantasmas:** si no se localiza la obra fichada, o la pagina/locus no contiene el texto citado,
   marcar `[VERIFICAR]`, registrar en `negative_space` y NO emitir la cita. No sustituir por conocimiento general.
7. **Entregar la materia prima:** fichas + citas textuales etiquetadas + lista de pendientes `[VERIFICAR]`.
   Si hay un solo comentario sobre el locus, esto cierra la skill. Si hay >=2 comentarios, continuar con la
   comparacion critica (pasos 8–12) ANTES de pasar a F3 (comparador) y al sellado de datos en HC2.
8. **Agrupar por POSTURA (no por autor):** colapsar los comentarios fichados en posturas sobre el locus.
   Dos autores que sostienen la misma lectura forman una postura; un autor que sostiene dos cosas a la vez
   se reparte. Nombrar cada postura por su tesis, no por su autor. (Juicio propio -> `[INT:...]`.)
9. **Marcar CONVERGENCIAS y DIVERGENCIAS explicitas:** declarar, por escrito, en que coinciden las posturas
   (convergencia) y en que chocan (divergencia). Cada convergencia/divergencia se ancla a las citas `[COM:...]`
   que la sostienen y se etiqueta `[INT:...]` como afirmacion comparativa de GEDEON.
10. **Explicar POR QUE divergen:** por cada divergencia mayor, identificar la causa probable del desacuerdo —
    presuposicion teologica, tradicion del comentarista, metodo (gramatico-historico vs. teologico-canonico
    vs. devocional), o tier (T2 exegetico vs. T3 homiletico). Si el corpus no da la causa, nombrarla como
    hipotesis y marcar `[VERIFICAR]`; no inventar la motivacion del autor.
11. **EVALUAR el apoyo en el texto/contexto:** usando los lentes exegeticos de F3 (sintactico,
    historico-cultural) y el sentido llano del locus, evaluar cual lectura tiene mejor apoyo. La evaluacion es
    un juicio razonado `[INT:...]`, no un decreto: expone el criterio (p. ej. "la sintaxis de la clausula
    favorece X"; "el trasfondo historico-cultural soporta Y") y traza a su evidencia. Si la evidencia
    disponible no permite decidir, decirlo y marcar `[VERIFICAR]`; el sistema NO impone postura.
12. **Producir la MATRIZ de comparacion:** tabla con filas = posturas y columnas = lectura del locus /
    presuposicion o tradicion / metodo / tier / apoyo en el texto. Celdas factuales -> `[COM:...]`; celdas de
    juicio (convergencia, divergencia, causa, evaluacion) -> `[INT:...]`. La matriz + la sintesis de
    divergencias es la salida que alimenta el entendimiento del pasaje y pasa a F3/HC2.

## Adaptacion por pipeline (M-A)
La comparacion critica se incorpora a los tres pipelines, dosificada:
- **report:** aparato completo — matriz, convergencias/divergencias, causa del desacuerdo, evaluacion del
  apoyo textual y sintesis de divergencias, todo con sus tags.
- **class:** la divergencia mayor se reformula como PREGUNTA DE DISCUSION mas contexto didactico; la matriz
  se reduce a las 2–3 posturas centrales sin perder la trazabilidad `[COM]`/`[INT]`.
- **sermon:** manejo pastoral de la divergencia sin diluir el rigor — se nombra el desacuerdo y la lectura
  mejor apoyada en lenguaje accesible, conservando la separacion de voz y sin imponer postura.

## Guards / antifabricacion
- **Previene M5 (datos/citas fabricados):** ninguna cita sin obra fichada en el SSOT y sin texto textual localizable;
  comentario fantasma -> `[VERIFICAR]` + `negative_space`, nunca se emite. La comparacion critica solo opera
  sobre citas ya verificadas (pasos 1–7); no se confronta con material no localizado.
- **Previene conflacion de voz:** la cita del comentarista (`[COM]`) queda tajantemente separada de la sintesis
  propia (`[INT]`); aplica la separacion de procedencia (Regla 4) entre comentario (opinion) y sintesis propia.
  Toda afirmacion comparativa (convergencia, divergencia, causa, evaluacion) es voz de GEDEON -> `[INT:...]`,
  jamas `[COM]`.
- **No impone postura (Regla 10):** la evaluacion del apoyo textual expone criterio y evidencia; cuando el
  corpus o los lentes no permiten decidir, marca `[VERIFICAR]` en vez de decretar un ganador. Discernir el
  desacuerdo y exponer las lecturas con su razon, no zanjarlo por autoridad.
- **Exige tags:** toda cita lleva `[COM:Autor_anio_pPAG]` apuntando a una ficha real; toda aportacion propia
  —incluida cada celda de juicio de la matriz— lleva `[INT:...]`.
- **Tiering obligatorio (Regla 4 / canon):** cada cita declara T2 o T3; el comparador y GED-VER-13 deben poder
  leer el tier. El tier es ademas un eje de la matriz: una divergencia entre un T2 exegetico y un T3 homiletico
  no se evalua como si ambos pesaran igual.
- **Apoya M2/M7:** al conservar el locus y separar la voz, no se puede presentar la opinion de un comentarista
  descontextualizada (M2) ni como sentido llano del texto (M7); esa evaluacion queda para GED-COM-06/GED-VER-13.

## Criterios de aceptacion (checkables)
- [ ] Cada comentario usado tiene una ficha en el SSOT de referencia con `autor`, `anio`, `obra`, `tier`, `locus`.
- [ ] Cada cita tiene tier explicito (T2 o T3).
- [ ] Cada cita es TEXTUAL entre comillas y lleva `[COM:Autor_anio_pPAG]` que apunta a una ficha existente.
- [ ] Ninguna cita textual contiene parafrasis ni aportacion propia de GEDEON dentro de las comillas.
- [ ] Toda aportacion/conclusion propia esta fuera de las comillas y etiquetada `[INT:...]`, no `[COM]`.
- [ ] Cero citas con `[COM]` cuya obra/pagina no exista o no contenga el texto; las no localizables estan en
      `negative_space` marcadas `[VERIFICAR]` y no se emitieron (M5 cubierto).
- [ ] Cuando hay >=2 comentarios sobre el locus, la salida NO es una enumeracion: agrupa por POSTURA y declara
      CONVERGENCIAS y DIVERGENCIAS explicitas.
- [ ] Cada divergencia mayor tiene una causa identificada (presuposicion / tradicion / metodo / tier) o queda
      marcada `[VERIFICAR]` si el corpus no la sostiene.
- [ ] La evaluacion de apoyo textual expone criterio y evidencia (lentes de F3 / sentido llano) y va etiquetada
      `[INT:...]`; cuando no se puede decidir, esta marcada `[VERIFICAR]` y no se impone postura.
- [ ] Se emite una MATRIZ de comparacion (posturas x lectura/presuposicion/metodo/tier/apoyo) con celdas
      factuales trazables a `[COM:...]` y celdas de juicio etiquetadas `[INT:...]`.
- [ ] La comparacion es GENEROSA: cuando el corpus lo permite, reune >=3 voces/posturas pertinentes (no la
      pareja minima), obtenidas por barrido rico (SK-BAR-001), y discute cada postura NARRATIVAMENTE (su
      razonamiento), no como pildora aislada.
