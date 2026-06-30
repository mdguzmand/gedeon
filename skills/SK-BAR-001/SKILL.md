# SK-BAR-001 — barrido-rico-de-corpus

> **Categoria:** recuperacion · **La ejecuta:** GED-COR-01, GED-COM-06 · **Fase/Gate:** F2–F3

## Proposito
Hacer un **barrido RICO** (no superficial) de los PDF del corpus para recuperar TODO lo que una obra
dice sobre el locus en estudio, **con su contexto**, de modo que la comparacion (SK-COM-001) y la
exegesis descansen sobre el ARGUMENTO COMPLETO de cada autor y no sobre una linea suelta. Resuelve la
"mirada superficial": una sola frase anclada al numero de versiculo pierde el desarrollo del autor y
puede tergiversarlo (M2/M5). El barrido es **multi-ancla**, captura el **bloque completo** de
discusion y conserva el **contexto circundante**.

## Cuando se invoca
- **F2 (GED-COR-01):** al cargar selectivamente las obras cuyo `alcance` cubre el libro de la
  pericopa, para extraer de cada una su tratamiento del locus.
- **F3 (GED-COM-06):** al preparar la materia prima de la comparacion critica; el barrido alimenta a
  SK-COM-001 con dossiers ricos por obra, no con pildoras.

## Metodo del barrido (multi-ancla · bloque · contexto)
1. **Resolver la obra y su paginacion** desde `config/corpus_manifest.json` (clave de cita, `alcance`,
   `legibilidad`). Obras `escaneado/mixto` no OCR-izadas NO son citables textualmente (marcar y omitir
   cita textual hasta re-source/OCR).
2. **Multi-ancla — localizar TODOS los loci** donde la obra trata el pasaje, no solo uno:
   - (a) **encabezado de pericopa/seccion** (p. ej. «5:16-26», «La vida en el Espiritu»);
   - (b) **numero(s) de versiculo** y el rango, en todas sus grafias («5:18», «v. 18», «ver. 18»);
   - (c) **frases distintivas** del texto base (anclaje por FRASE, no solo por numero: «guiados por el
     Espiritu», «bajo la ley») — evita el falso match del numero suelto;
   - (d) **lema / termino clave** (la palabra original o su transliteracion; el termino teologico);
   - (e) **referencias que el autor hace al pasaje desde OTRA seccion** (introduccion del libro,
     excursus, indice tematico, comentario a un paralelo).
   - (f) **introduccion / destinatarios del comentario** (cuando el lente de contexto GED-EXE-02 lo
     requiere): barrer ADEMAS las PRIMERAS paginas del comentario al libro —intro, destinatarios,
     ocasion, fecha, debate de identidad—, donde vive el trasfondo historico-cultural; NO solo el locus
     del versiculo. Omitir la intro produce un contexto generico (defecto).
3. **Extraer el BLOQUE completo de discusion**, no una linea: desde el inicio del tratamiento del
   autor (intro de la seccion / lema del versiculo) hasta el cierre de su comentario al locus,
   **cruzando paginas y columnas** si el bloque las cruza.
4. **Conservar el contexto circundante** (parrafo previo y siguiente). El contexto se guarda aunque no
   se cite, para que SK-COM-001/GED-COM-06 puedan "explicar, no solo extraer" y para que ninguna cita
   quede descontextualizada.
5. **De-duplicar y ensamblar** un **dossier por obra**: «lo que el autor X dice sobre el locus», con
   paginas exactas y el bloque verbatim disponible para citar.
6. **Registrar procedencia y huecos:** cada bloque con su pagina; lo no hallado (la obra no trata el
   locus, o esta en seccion no OCR-izada) → `negative_space` / `[VERIFICAR]`, sin rellenar.

## Entradas -> Salidas
- **Entradas:** PDF (y sidecar OCR cuando exista) de las obras pre-filtradas por libro (GED-COR-01);
  referencia del locus + frases distintivas del texto base; `corpus_manifest.json`.
- **Salidas:** por obra, un **dossier del locus** = bloque(s) verbatim con pagina + contexto
  circundante + lista de loci hallados; pendientes en `negative_space`. Materia prima tageable
  `[COM:Autor_anio_pNNN]` lista para SK-COM-001 / GED-COM-06.

## Guards / antifabricacion
- **No miradas superficiales:** la unidad de recuperacion es el BLOQUE de discusion (intro+desarrollo),
  no la linea del versiculo.
- **No descontextualizar (M2):** se conserva el contexto; una cita cuyo sentido cambia sin su entorno
  se entrega CON su entorno.
- **No fabricar (M5):** solo se entrega lo efectivamente hallado por *slice* en el PDF/OCR; obra sin
  tratamiento del locus → se dice, no se inventa.
- **Legibilidad:** obras `escaneado/mixto` sin OCR no se citan textualmente; se marcan para re-source/OCR.
- **Selectivo por libro (no exhaustivo ciego):** barre a fondo SOLO las obras cuyo `alcance` cubre el
  libro (no abre el comentario de Ester para estudiar Efesios). La riqueza es **profundidad sobre lo
  pertinente**, no volumen indiscriminado.
- **La pagina del dossier es LA referencia citable (v1.5):** cada bloque se marca con su pagina de forma
  INEQUIVOCA —la **pagina fisica del PDF**, con prefijo `PDFpag.` (distinta del nº de LINEA del archivo y
  de la pagina impresa del libro). Los consumidores (GED-ASM-12, lentes) citan ESE marcador LITERAL;
  esta prohibido derivar la pagina de un nº de linea, de una pagina impresa inferida o de memoria. Si se
  necesita la pagina impresa, se lee del propio texto (encabezado/pie de pagina), no se inventa.
- **Cache != frontera (v1.5):** el dossier es un recorte del PDF. Prohibido que un consumidor concluya
  «no existe en el corpus» / marque `[VERIFICAR]` sobre una obra del manifiesto mirando solo el dossier;
  si la pagina/entrada falta en el dossier, se lee el PDF COMPLETO antes de puntear. Un hueco del barrido
  se etiqueta `NO-EN-DOSSIER (cache miss)`, nunca «la obra no lo trae».

## Criterios de aceptacion (checkables)
- [ ] Por cada obra pertinente se buscaron los 5 tipos de ancla (encabezado, versiculo, frase, lema,
      refs internas), no solo el numero de versiculo.
- [ ] Lo recuperado es el BLOQUE de discusion (intro+desarrollo) con paginas, no una linea aislada.
- [ ] Cada bloque conserva su contexto circundante para evitar descontextualizacion.
- [ ] El dossier por obra esta de-duplicado y con procedencia (pagina) por bloque.
- [ ] Obras no pertinentes por `alcance` NO se barrieron; obras no OCR-izadas quedaron marcadas no
      citables.
- [ ] Lo no hallado quedo en `negative_space` / `[VERIFICAR]`, sin relleno.
