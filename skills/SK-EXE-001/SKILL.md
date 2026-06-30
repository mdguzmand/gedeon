# SK-EXE-001 — sintesis-del-nucleo-exegetico

> **Categoria:** exegesis · **La ejecuta:** GED-SYN-07 · **Fase/Gate:** F4 (Nucleo & SELLADO) -> sella en HC2

## Proposito
Integrar las salidas de los cinco lentes de F3 (contexto, sintaxis, lexico, canon/refs, comparador de comentarios) en UN dossier de significado coherente y trazable, que constituye los DATOS COMPROBABLES a SELLAR en HC2. Resuelve el problema de pasar de hallazgos dispersos por lente a un "significado" unico del pasaje, donde cada afirmacion CITA su dato comprobable y declara su movimiento hermeneutico, sin que la interpretacion se disfrace de dato. Produce el objeto sellable que aguas abajo (F5–F7) consumen sin alterar.

## Cuando se invoca
- Fase F4, una vez que GED-EXE-02, GED-SIN-03, GED-LEX-04, GED-CAN-05 y GED-COM-06 han entregado sus salidas de F3.
- Es la antesala del GATE CRITICO HC2: el dossier que esta skill produce es exactamente lo que el operador aprueba/devuelve a re-exegesis. Tras "Aprobar" en HC2, los datos quedan sellados (solo lectura) (R6).

## Entradas -> Salidas
- Entradas:
  - Salidas de F3 por lente: contexto historico-cultural-social [TXT]/[COM], sintaxis [MOR], lexico/etimologia con guard anti-falacia [LEX], referencias cruzadas/contexto canonico [XREF], comparador de comentarios por tier [COM].
  - SSOT de referencia con procedencia y tiering (T1/T2/T3) de F2.
  - Delimitacion de pericopa, genero y metodo hermeneutico fijados en F1/HC1.
- Salidas:
  - `nucleo_exegetico` (objeto sellable): sintesis del significado del pasaje, afirmacion por afirmacion, cada una con su(s) tag(s) de dato comprobable y su movimiento hermeneutico declarado.
  - Bloque de LECTURAS ALTERNATIVAS para todo punto disputado (R10), antes de cualquier preferencia.
  - Registro de tensiones/lagunas no resueltas remitidas a `negative_space` o marcadas `[VERIFICAR]`.

## Procedimiento
1. Reunir las salidas de los cinco lentes y verificar que cada una llega con sus tags de procedencia y su tier (T1/T2/T3). Si falta procedencia o tier en algun item, marcar `[VERIFICAR]` y NO incorporarlo como dato.
2. Por unidad de significado (clausula/frase del pasaje), cruzar lo que dice cada lente y redactar la afirmacion exegetica de sintesis. Cada afirmacion lleva `[INT:...]` y apunta explicitamente a su dato comprobable: `[TXT]`/`[MOR]`/`[LEX]`/`[XREF]`/`[COM]` (R3).
3. Declarar el movimiento hermeneutico de cada afirmacion (p. ej. del uso lexico en contexto, de la estructura sintactica, del paralelo canonico). El movimiento debe ser visible y trazable, no implicito.
4. Identificar todo punto disputado (variantes de lectura, ambiguedad sintactica, sentido lexico discutido, divergencia entre comentarios T2). Para cada uno, EXPONER las lecturas alternativas legitimas con su dato comprobable, ANTES de senalar cualquier preferencia (R10, cubre M9).
5. Mantener separacion tajante de procedencia (R4): texto != lexico != comentario (opinion) != doctrina != sintesis propia. No fundir un sentido lexico con una conclusion, ni una opinion T2 con el texto.
6. Aplicar la regla de oro (R5): el dossier fija SIGNIFICADO; NO incluye aplicacion, neumatologia ni homiletica (esas viven en F5/F6). Si algo es aplicacion, se remite, no se sella.
7. Consolidar tensiones no resueltas y lagunas en el registro correspondiente; no rellenar con conocimiento general no citado (R2).
8. Emitir el objeto `nucleo_exegetico` como UNIDAD sellable y entregarlo a HC2. Si HC2 devuelve "Re-exegesis", reabrir solo lo senalado; si "Aprobar", los datos quedan sellados (solo lectura) (R6).

## Guards / antifabricacion
- Prohibe sintetizar afirmaciones sin dato comprobable: toda afirmacion de significado exige `[INT:...]` apuntando a `[TXT]`/`[MOR]`/`[LEX]`/`[XREF]`/`[COM]` (R3); previene M5 (datos/citas fabricados) al rechazar items sin procedencia/tier.
- No deja que un sentido lexico aislado o una etimologia funden el significado: el sentido viene del USO en contexto (R7); cubre M4 (falacia etimologica) y M6 (transferencia ilegitima de totalidad).
- Mantiene la separacion de procedencia (R4): impide presentar opinion de comentario (T2) como texto, o sintesis propia como dato; reduce riesgo de M1 (eisegesis) y M2 (prooftexting/descontextualizacion) al exigir contexto literario en cada afirmacion.
- Fuerza la exposicion de alternativas en disputados (R10): cubre M9 (supresion de alternativas).
- Bloquea el salto a aplicacion: el dossier es solo significado (R5); previene M8 (sobre-aplicacion) al diferir aplicacion a F5/F6.
- No importa conceptos modernos al texto: cubre M3 (anacronismo) al exigir que cada movimiento hermeneutico se ancle en el dato comprobable del pasaje.

## Criterios de aceptacion (checkables)
- [ ] Cada afirmacion del `nucleo_exegetico` lleva al menos un tag de dato comprobable (`[TXT]`/`[MOR]`/`[LEX]`/`[XREF]`/`[COM]`) y un `[INT:...]` asociado. (0 afirmaciones sin dato comprobable.)
- [ ] Cada afirmacion declara explicitamente su movimiento hermeneutico. (0 movimientos implicitos.)
- [ ] Todo item incorporado como dato tiene procedencia y tier (T1/T2/T3) registrados; los que no, estan marcados `[VERIFICAR]` y NO se usan como dato.
- [ ] Para cada punto disputado existe un bloque de lecturas alternativas presentado ANTES de cualquier preferencia (R10/M9). (0 disputados sin alternativas.)
- [ ] El dossier no contiene aplicacion, neumatologia ni homiletica (R5): esos elementos estan ausentes o remitidos a F5/F6.
- [ ] La separacion de procedencia se mantiene (R4): ninguna opinion T2 ni sintesis propia aparece etiquetada como texto/lexico.
- [ ] Ningun significado se sostiene solo en etimologia/raiz o en un cognado (R7); todo sentido lexico se valida por uso en contexto. (0 violaciones de M4/M6.)
- [ ] El objeto `nucleo_exegetico` se entrega como unidad unica, lista para HC2 y para SELLADO tras "Aprobar".
