# SK-VFY-001 — Verificacion de integridad y checklist de fallos teologicos

> **Categoria:** verificacion · **La ejecuta:** GED-VER-13 · **Fase/Gate:** F7 (gate)

## Proposito
Garantizar que el entregable y los working docs no contengan datos fabricados ni
afirmaciones interpretativas sin datos comprobables, y que esten libres de los nueve fallos
hermeneuticos del CANON. Esta skill es el **GATE** de salida: confronta cada cita
(Strong, lema, morfologia, referencia cruzada, comentario, articulo confesional)
contra el SSOT sellado tras HC2 y corre el checklist M1–M10. Cualquier hallazgo
**DETIENE el pipeline**.

El verificador **reporta, NO corrige**: emite el reporte de hallazgos y devuelve el
control al orquestador. La correccion la ejecuta el agente redactor que produjo el
material (no GED-VER-13).

## Cuando se invoca
En **F7 (Ensamble & Verificacion)**, antes de **HC5 (Entregable)**, sobre la salida
ensamblada por GED-ASM-12 y sus working docs. Es condicion necesaria para pasar a
HC5: si el reporte contiene >=1 hallazgo, el pipeline se detiene y no avanza a HC5.

## Entradas -> Salidas
- **Entradas:**
  - Documento ensamblado (clase | informe | sermon) y sus working docs con tags de procedencia.
  - SSOT de referencia sellado (corpus tier T1/T2/T3 de GED-COR-01) y nucleo exegetico sellado tras HC2.
  - Mapa de tags: [TXT] [MOR] [LEX] [XREF] [COM] [DOC] [INT].
- **Salidas:**
  - Reporte de verificacion: lista de hallazgos con {id, ubicacion, tag, modo M1–M10, severidad, agente redactor responsable}.
  - Veredicto binario del gate: **PASA** (0 hallazgos) | **DETIENE** (>=1 hallazgo).
  - NO produce correcciones (las hace el redactor correspondiente).

## Procedimiento
1. **Inventario de afirmaciones.** Extraer toda afirmacion interpretativa marcada [INT] y verificar que cada una apunte a >=1 dato comprobable ([TXT]/[MOR]/[LEX]/[XREF]/[COM]/[DOC]). [INT] sin dato comprobable = hallazgo.
2. **Verificacion de existencia (dato comprobable).** Para cada tag de dato, confrontar contra el SSOT sellado:
   - [LEX:Gxx_strong] / [LEX:lema_vine]: el numero Strong y el lema existen en el corpus T1 provisto.
   - [MOR:...]: el parsing/morfologia coincide con la fuente T1; no inventado.
   - [TXT:...]: el texto citado coincide textual (palabra por palabra) con la version provista.
   - [XREF:A->B]: la referencia cruzada existe y es la citada.
   - [COM:Autor_anio_p]: la cita es textual y existe en el comentario provisto (no comentario fantasma).
   - [DOC:art]: el articulo confesional existe en el corpus doctrinal provisto.
   Cualquier dato no localizable en el SSOT = hallazgo (no se marca [VERIFICAR] aqui; eso es upstream).
3. **Verificacion de tier.** Confirmar que cada cita declara su tier (T1/T2/T3) y que las conclusiones factuales no se apoyan solo en T2/T3 presentado como T1.
4. **Checklist de fallos teologicos.** Correr M1–M10 (tabla abajo) sobre el documento; registrar cada deteccion como hallazgo con su modo.
4b. **Auditoria de resolucion (M10).** Para cada `[VERIFICAR]` del documento, confirmar que se AGOTO la resolucion antes de marcarlo (se leyo la fuente del corpus / se corrio OCR / se busco en web abierta-oficial / se evaluo una sintesis fundamentada `[INT]` para un hecho bien establecido). Un `[VERIFICAR]` reflejo o resoluble = hallazgo M10; un entregable SATURADO de `[VERIFICAR]` = hallazgo de defecto. Reportar el conteo de `[VERIFICAR]` y cuales son genuinamente irresolubles.
4c. **Auditoria de PAGINAS y CONSISTENCIA (v1.5 — modo M10b).**
   (i) **Pagina↔contenido:** por cada cita `[COM:X_pNN]` / `[LEX:..._pNN]`, confirmar que el numero de
   pagina aparece LITERAL como marcador de pagina en el dossier de esa obra (o que se re-cotejo contra el
   PDF completo) **y** que el contenido de esa pagina sostiene la afirmacion —ligar pagina↔contenido con
   el FRAGMENTO textual, no solo con el numero. Una pagina que no figura en el dossier, o que figura con
   otro contenido (caso tipico: el numero citado es la LINEA del extracto o una pagina impresa inferida,
   no la pagina del dossier) = hallazgo M10b.
   (ii) **Consistencia interna:** el documento no puede contener dos afirmaciones que se CONTRADIGAN, ni
   una afirmacion de AUSENCIA («no hay X / no existe en el corpus», `[VERIFICAR]` X) cuando X aparece en
   otra parte del documento o en el MANIFIESTO del corpus. La ausencia se coteja SIEMPRE contra el
   manifiesto + PDF completo, NUNCA solo contra el dossier del barrido.
   (iii) **Citas heredadas:** toda cita arrastrada de un nucleo/version previa se trata como NO verificada
   hasta re-cotejarla en este run; pagina sin re-cotejo = hallazgo.
   Cualquiera de (i)-(iii) -> veredicto DETIENE.
5. **Marcado pastoral/neumatologico.** Confirmar que neumatologia y aplicacion estan marcadas como reflexion (Regla 9) y no como dato exegetico.
6. **Emitir reporte y veredicto.** Si hallazgos == 0 -> PASA. Si >=1 -> DETIENE; ruta cada hallazgo al agente redactor responsable y devuelve control al orquestador. **No editar el documento.**

## Checklist de fallos teologicos (M1–M10)

| Modo | Nombre | Que caza |
|------|--------|----------|
| M1 | Eisegesis | Significado leido DENTRO del texto que no se deriva de el. |
| M2 | Prooftexting / descontextualizacion | Versiculo usado fuera de su contexto literario. |
| M3 | Anacronismo | Concepto moderno importado al texto antiguo. |
| M4 | Falacia etimologica / de raiz | Sentido sacado de etimologia o cognados en vez del uso en contexto. |
| M5 | Datos lexicos / citas fabricados | Strong inexistente, morfologia falsa, comentario fantasma. |
| M6 | Transferencia ilegitima de totalidad | Todos los sentidos de una palabra cargados en una sola aparicion. |
| M7 | Conflacion doctrinal | Distintivo denominacional presentado como el sentido llano del texto. |
| M8 | Sobre-aplicacion | Saltar de texto a aplicacion sin establecer significado; universalizar lo culturalmente especifico. |
| M9 | Supresion de alternativas | Omitir lecturas alternativas legitimas en pasajes disputados. |
| M10 | Punteo / verificacion no resuelta | `[VERIFICAR]` puesto sin AGOTAR la resolucion (leer la fuente del corpus / correr OCR / buscar en web abierta-oficial / afirmar sintesis fundamentada `[INT]` sobre un hecho bien establecido), o entregable SATURADO de `[VERIFICAR]`. No es rigor: es defecto de resolucion. (No confundir con M5: M5 caza una cita FABRICADA; M10 caza una verificacion RESOLUBLE que no se resolvio.) |
| M10b | Pagina / consistencia (v1.5) | (i) numero de pagina de una cita que NO figura en el dossier o que apunta a otro contenido (nº de LINEA del extracto, pagina impresa inferida o inventada); (ii) afirmacion de AUSENCIA («no hay X en el corpus») contradicha por X presente en el documento o el manifiesto; (iii) cita HEREDADA sin re-cotejo. El barrido es cache, no frontera: la pagina citable es la del dossier/PDF, jamas la linea. |

## Guards / antifabricacion
- **Existencia obligatoria:** ningun [LEX]/[MOR]/[TXT]/[XREF]/[COM]/[DOC] pasa si no se localiza en el SSOT sellado (Reglas 1, 2; modo M5).
- **Trazabilidad interpretativa:** todo [INT] debe apuntar a su dato comprobable y declarar movimiento hermeneutico (Regla 3).
- **Separacion de procedencia:** verifica que texto != lexico != comentario != doctrina != sintesis no se confundan (Regla 4; modos M7, M2).
- **Anti-falacia lexica:** sentido por uso, no por raiz/etimologia ni totalidad transferida (Reglas 7; modos M4, M6).
- **Significado antes que aplicacion:** detecta sobre-aplicacion (Regla 5; modo M8).
- **Alternativas en disputado:** exige exposicion de lecturas legitimas antes de la lectura AoG (Reglas 8, 10; modo M9).
- **Pastoral/neumatologia marcada:** reflexion teologica nunca como dato exegetico (Regla 9).
- **Rol limitado:** el verificador NO corrige, NO reescribe, NO altera los datos sellados (solo lectura) (Regla 6). Solo reporta y rutea.

## Criterios de aceptacion (checkables)
- [ ] Todo tag de dato ([TXT]/[MOR]/[LEX]/[XREF]/[COM]/[DOC]) del documento esta localizado en el SSOT sellado; conteo de no-localizables == 0.
- [ ] Toda afirmacion [INT] apunta a >=1 dato comprobable y declara movimiento hermeneutico; conteo de [INT] huerfanos == 0.
- [ ] Cada cita declara su tier (T1/T2/T3); conteo de citas sin tier == 0.
- [ ] Checklist M1–M10 corrido sobre el documento completo; cada modo evaluado y registrado.
- [ ] Cada `[VERIFICAR]` corresponde a una afirmacion MATERIAL genuinamente irresoluble tras agotar corpus/OCR/web/sintesis; cero `[VERIFICAR]` reflejos o resolubles, y el documento NO esta saturado de `[VERIFICAR]` (M10).
- [ ] (M10b) Cada cita usa el numero de pagina LITERAL del dossier (o re-cotejado contra el PDF), ligado a su fragmento textual; cero paginas inexistentes o derivadas del nº de linea; cero afirmaciones de ausencia contradichas por presencia en el documento/manifiesto; cero citas heredadas sin re-cotejo.
- [ ] Neumatologia y aplicacion marcadas como reflexion (Regla 9); conteo de reflexion presentada como dato == 0.
- [ ] El reporte de verificacion existe y trae veredicto binario (PASA | DETIENE).
- [ ] Si hallazgos >= 1 -> veredicto == DETIENE y el pipeline NO avanza a HC5.
- [ ] El verificador no modifico el documento ni los datos comprobables (diff de contenido por GED-VER-13 == 0); todo hallazgo quedo ruteado a su agente redactor.
