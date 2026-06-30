# SK-PROV-001 — Separacion de procedencia

> **Categoria:** procedencia · **La ejecuta:** GED-COR-01, GED-EXE-02, GED-COM-06 (transversal) · **Fase/Gate:** F2–F7

## Proposito
Garantizar que cada pieza de informacion en los working docs lleve una etiqueta de procedencia y que las capas no se mezclen (Regla Inquebrantable 4). Resuelve el riesgo de que una opinion de comentario, un articulo doctrinal o una sintesis propia se presenten como si fueran el texto biblico o un dato lexico. Mantiene operativa la frontera entre **datos comprobables** (se sellan tras HC2) y **la capa de interpretacion** (se discute, no se afirma como dato).

## Cuando se invoca
- F2 (ingesta de corpus): al cargar comentarios/lexicos/diccionarios al SSOT de referencia, asignando tier y procedencia.
- F3–F4 (exegesis y nucleo): cada lente etiqueta lo que cita; el sintetizador no funde categorias.
- F5–F7 (reflexion, empaque, ensamble): contraste doctrinal, verificacion y coherencia comprueban que las etiquetas siguen intactas antes de cada gate (HC2 sellado, HC4 revision, HC5 entregable).
- Transversal: aplicable en cualquier momento en que un agente escriba una afirmacion que dependa de una fuente.

## Entradas -> Salidas
- Entradas:
  - Fragmentos de texto biblico, parsing/morfologia, entradas lexicas, referencias cruzadas (datos comprobables).
  - Citas textuales (palabra por palabra) de comentarios (opinion) y articulos confesionales (doctrina).
  - Afirmaciones interpretativas redactadas por los lentes y el sintetizador.
- Salidas:
  - Cada pieza envuelta en su tag de procedencia correcto.
  - Toda afirmacion `[INT]` apuntando explicitamente a uno o mas tags de datos comprobables.
  - Reporte de violaciones de capa (mezclas, tags ausentes, `[INT]` sin anclaje) para el agente redactor responsable.

## Procedimiento
1. **Clasificar la pieza** segun su origen y asignar el tag exacto:
   - `[TXT:...]` texto original / version provista — **dato comprobable**.
   - `[MOR:...]` morfologia / parsing — **dato comprobable**.
   - `[LEX:..._strong]` / `[LEX:..._vine]` entrada lexica — **dato comprobable**.
   - `[XREF:A->B]` referencia cruzada — **dato comprobable**.
   - `[COM:Autor_anio_pNNN]` cita textual de comentario — **opinion** (T2).
   - `[DOC:VF-artN]` articulo confesional AoG — **doctrina** (no es exegesis).
   - `[INT:...]` afirmacion interpretativa / sintesis propia — **la interpretacion**.
2. **Anclar toda `[INT]`**: cada afirmacion interpretativa debe referenciar al menos un tag de datos comprobables (`[TXT]`/`[MOR]`/`[LEX]`/`[XREF]`); si no puede anclarse, se marca `[VERIFICAR]` o se envia a `negative_space`.
3. **No fundir categorias**: prohibido reescribir una `[COM]` o una `[DOC]` como si fuera `[TXT]`/`[LEX]`; prohibido presentar una `[INT]` sin tag como dato.
4. **Registrar tier** junto a `[COM]`/`[LEX]` (T1 factico / T2 interpretativo / T3 homiletico) para que contraste y verificacion sepan que estan citando.
5. **Barrido de integridad** antes de cada gate: detectar piezas sin tag, `[INT]` sin anclaje, o tags de capas distintas concatenados sin separacion; reportar como hallazgo.
6. **Limpieza solo en el entregable**: los tags se eliminan unicamente en la salida final (F7); en working docs permanecen siempre.

## Guards / antifabricacion
- Exige que todo dato lexico/morfologico/textual lleve tag de datos comprobables; previene que opinion o doctrina se cuelen como dato (cubre **M5** datos/citas fabricados al forzar procedencia citable).
- Hace visible la frontera texto vs. opinion vs. doctrina vs. sintesis: soporta la deteccion de **M7** (conflacion doctrinal: `[DOC]` presentado como sentido llano) y **M1** (eisegesis: `[INT]` sin anclaje en datos comprobables).
- Al obligar a que `[COM]` se marque como opinion T2/T3 y no como `[TXT]`, frena la importacion de lecturas ajenas al texto (apoya el control de **M2** prooftexting cuando se rastrea el contexto de la cita).
- No genera contenido teologico: solo etiqueta y separa; cualquier vacio se marca `[VERIFICAR]`, nunca se rellena.

## Criterios de aceptacion (checkables)
- [ ] Toda pieza informativa del working doc lleva exactamente un tag de procedencia de la lista canonica.
- [ ] No existe ninguna `[INT]` sin al menos un tag de datos comprobables (`[TXT]`/`[MOR]`/`[LEX]`/`[XREF]`) referenciado.
- [ ] Ninguna `[COM]` ni `[DOC]` aparece reescrita o presentada como `[TXT]`/`[MOR]`/`[LEX]`/`[XREF]`.
- [ ] Cada `[COM]` y `[LEX]` tiene tier declarado (T1/T2/T3).
- [ ] No hay tags de capas distintas fusionados en una misma afirmacion sin separacion explicita.
- [ ] Los tags persisten en working docs y solo se eliminan en el entregable final (F7).
- [ ] Cualquier pieza no verificable quedo marcada `[VERIFICAR]` o registrada en `negative_space`, sin relleno con conocimiento general.
