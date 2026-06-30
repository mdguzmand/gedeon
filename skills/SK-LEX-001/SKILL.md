# SK-LEX-001 — lookup-lexico-verificado

> **Categoria:** lexico · **La ejecuta:** GED-LEX-04 · **Fase/Gate:** F3

## Proposito
Consultar entradas lexicas (Strong / Vine y afines) UNICAMENTE desde el corpus
provisto y producir tags `[LEX]` verificados, evitando que el sentido de una palabra
se derive de su etimologia o de la suma de todos sus sentidos. El sentido viene del
USO en contexto (autor biblico, LXX / uso contemporaneo), no de la raiz.

## Cuando se invoca
Fase **F3** (Exegesis — lentes en paralelo), lente lexico/etimologico. Alimenta el
nucleo exegetico de **F4** y queda sujeta al **sellado** de los datos comprobables tras **HC2**.
No produce conclusiones interpretativas: entrega dato lexico citado con su tier.

## Entradas -> Salidas
- Entradas:
  - SSOT de referencia (F2 / GED-COR-01): entradas lexicas provistas (Strong, Vine,
    diccionarios), con su procedencia y tier (T1 primario/factico).
  - Lema / numero Strong objetivo y su ocurrencia en el pasaje, con `[TXT:...]` y,
    cuando exista, `[MOR:...]` del parsing.
  - Datos de uso disponibles en el corpus (otras apariciones del lema, uso en LXX /
    contemporaneo) si estan provistos.
- Salidas:
  - Tags `[LEX:Gxxxx_strong]` / `[LEX:lema_vine]` con la glosa citada TEXTUAL (palabra por palabra) del
    corpus y su tier.
  - Nota de USO: rango semantico atestiguado y el sentido seleccionado para ESTA
    ocurrencia, justificado por contexto.
  - Marcas `[VERIFICAR]` para todo lema, numero, glosa o forma no presente en el corpus.

## Procedimiento
1. Recibe el lema / numero Strong y la ocurrencia (`[TXT]` + `[MOR]` cuando exista).
2. Localiza la entrada EN EL CORPUS PROVISTO. Si no esta, NO la consultes de memoria:
   marca `[VERIFICAR]` y registra el faltante; no inventes numero, lema ni glosa.
3. Cita la glosa / definicion TEXTUAL y conserva la procedencia y el tier (T1) del
   item: `[LEX:Gxxxx_strong]` / `[LEX:lema_vine]`.
4. Enumera el rango semantico SOLO segun lo atestiguado en el corpus; no agregues
   acepciones de conocimiento general.
5. Aplica el GUARD ANTI-FALACIA: selecciona el sentido para esta ocurrencia por el
   USO en contexto (autor, co-texto, LXX / uso contemporaneo provisto), no por la
   etimologia ni por cognados (cubre M4).
6. No cargues todos los sentidos del rango en la unica aparicion: declara el sentido
   elegido y descarta los no pertinentes (cubre M6).
7. Entrega el dato lexico con su nota de uso. No emitas conclusion exegetica ni
   aplicacion (eso es la interpretacion: F4/F5/F6).

## Guards / antifabricacion
- Previene: numeros de Strong inexistentes, lemas falsos, morfologia inventada y
  glosas / acepciones no presentes en el corpus (M5; Regla 1).
- Exige procedencia: toda salida lleva tag `[LEX:...]` con tier y referencia al corpus;
  el dato lexico se mantiene separado de comentario, doctrina y sintesis (Regla 4).
- Cubre **M4** (falacia etimologica / de raiz): el sentido NO se deriva de etimologia
  ni cognados, sino del uso en contexto (Regla 7).
- Cubre **M6** (transferencia ilegitima de totalidad): prohibe cargar todo el rango
  semantico en una sola ocurrencia.
- Lo no verificable -> `[VERIFICAR]`; nunca se rellena con conocimiento general
  (Reglas 1 y 2).

## Criterios de aceptacion (checkables)
- [ ] Cada `[LEX:...]` emitido referencia una entrada PRESENTE en el corpus provisto;
      cero entradas tomadas de memoria.
- [ ] Cada glosa / definicion es TEXTUAL del corpus y conserva tier (T1) y procedencia.
- [ ] Todo lema, numero Strong, forma o glosa no hallado en el corpus esta marcado
      `[VERIFICAR]` y registrado; ninguno fue inventado.
- [ ] El sentido seleccionado para la ocurrencia esta justificado por USO en contexto
      (autor / co-texto / LXX / uso contemporaneo), no por etimologia ni cognados (M4).
- [ ] Se declara el sentido unico elegido para la ocurrencia y no se acumula el rango
      semantico completo sobre ella (M6).
- [ ] La salida es dato lexico con nota de uso; no contiene conclusion exegetica,
      doctrinal ni aplicacion.
