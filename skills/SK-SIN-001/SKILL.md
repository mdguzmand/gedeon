# SK-SIN-001 — analisis-sintactico-por-niveles

> **Categoria:** sintaxis · **La ejecuta:** GED-SIN-03 · **Fase/Gate:** F3

## Proposito
Construir el **diagrama sintactico por niveles** (jerarquico) de la pericopa: pasar del parsing
palabra-a-palabra a la ARQUITECTURA del argumento. La skill aplica el metodo academico de
**fraseo / flujo de oracion** (*phrasing / sentence-flow / clausal layout*): dispone cada
proposicion (clausula) en su NIVEL —la principal en el margen; las subordinadas indentadas bajo la
clausula de la que dependen, "indentar = subordinar"— y rotula la **relacion logica** de cada enlace
con una taxonomia explicita. La sangria muestra la profundidad de subordinacion; los rotulos
muestran como se conecta el pensamiento. Por ultimo identifica la **proposicion portante** (donde
recae el peso del argumento) y traza su **flujo**. Cubre **M-C**. No emite tesis teologica (eso es
F4/GED-SYN-07); produce ESTRUCTURA anclada a `[MOR]`/`[TXT]`/conectores.

## Metodo y bibliografia (hacerlo correctamente)
El procedimiento sigue las tecnicas establecidas de **trazado del argumento** (*argument tracing*),
no una intuicion ad hoc:
- **Phrasing / sentence-flow / clausal layout** (A. Naselli; D. Huffman): regla operativa =
  «**indentar para subordinar**». La clausula principal queda a la izquierda y cada frase o clausula
  que la modifica se indenta bajo ella, un nivel por grado de subordinacion.
- **Bracketing / arcing** (J. Piper y T. Steller, a partir de D. Fuller; plataforma Biblearc;
  avalado por T. Schreiner): partir el pasaje en **proposiciones** (una idea verbal simple) y
  reconectarlas por **niveles**, rotulando la **relacion logica** de cada enlace.
- **Argument tracing** (J. DeRouchie): (1) jerarquia del texto, (2) relacion logica de cada enlace,
  (3) diagrama, (4) **el peso recae en la proposicion principal** —en una condicional, la apodosis—,
  (5) la estructura funda el bosquejo exegetico.

GEDEON adopta el nivel **phrasing** (NO el diagramado gramatical exhaustivo tipo Reed-Kellogg):
suficiente para exhibir la logica sin sobre-formalizar. La asignacion de cada relacion es
**inferencia** (`[INT]`) anclada al conector/parsing que la justifica, nunca un decreto.

## Taxonomia de relaciones logicas
Cada enlace (regente→dependiente, o entre coordinadas) se rotula con UNA relacion de esta taxonomia,
citando el conector que la senala. Conector ambiguo o ausente → relacion **provisional** + `[VERIFICAR]`.

**1. COORDINADAS** (proposiciones del mismo nivel, sin subordinacion):
- `[SERIE]` — elementos en lista, sin progresion · `[PROGRESION]` — avanzan hacia un clImax ·
  `[ALTERNATIVA]` — opciones contrapuestas («o… o»)

**2. SUBORDINADAS — apoyo por REAFIRMACION** (la dependiente re-dice la principal con otras palabras):
- `[ACCION-MANERA]` · `[COMPARACION]` · `[NEGATIVO-POSITIVO]` (o positivo-negativo) ·
  `[IDEA-EXPLICACION]` · `[PREGUNTA-RESPUESTA]` · `[GENERAL-ESPECIFICO]` (o especifico-general)

**3. SUBORDINADAS — apoyo por DECLARACION DISTINTA** (la dependiente aporta algo nuevo que sostiene la principal):
- `[FUNDAMENTO/CAUSA]` (ground; «porque, pues, ya que») · `[INFERENCIA]` («por tanto, asi que») ·
  `[BILATERAL]` (doble fundamento) · `[ACCION-RESULTADO]` · `[ACCION-PROPOSITO]` («para que, a fin de») ·
  `[CONDICIONAL]` (si→entonces; el peso recae en la apodosis) · `[TEMPORAL]` («cuando, mientras») ·
  `[LOCATIVO]` («donde») · `[SITUACION-RESPUESTA]`

**4. SUBORDINADAS — apoyo por CONTRASTE**:
- `[CONCESIVO]` («aunque… sin embargo») · `[CONTRASTE]` (adversativo simple, «pero, sino»)

*(Esta taxonomia reemplaza la lista corta previa: condicion→consecuencia = `[CONDICIONAL]`;
proposito = `[ACCION-PROPOSITO]`; causa = `[FUNDAMENTO/CAUSA]`; coordinacion = `[SERIE]`/`[PROGRESION]`.)*

## Cuando se invoca
Fase **F3** (Exegesis — lentes en paralelo), lente sintactico-gramatical, DESPUES del parsing
morfologico y el mapeo de conectores y dependencias (pasos previos de GED-SIN-03). Su salida
—parsing + diagrama por niveles + proposicion portante— alimenta la sintesis del nucleo exegetico
en **F4** (GED-SYN-07) y queda sujeta al **sellado** del dato comprobable tras **HC2** (Regla 6).
La estructura jerarquica y el flujo del argumento son inferencia propia (`[INT]`); el parsing que
los sostiene es dato.

## Entradas -> Salidas
- **Entradas:**
  - Texto base fijo de la pericopa, ya extraido con `[TXT:<ref>]` (SK-EXT-001).
  - Morfologia/parsing provistos en el corpus (TOOL-MOR), con tag `[MOR:<ref>]` por palabra analizada.
  - Segmentacion en oraciones/clausulas, nucleos verbales, mapa de conectores y cadena de
    dependencias ya producidos por GED-SIN-03 (sus pasos 2–4).
  - Entradas lexicas de apoyo (TOOL-LEX) SOLO para desambiguar funcion gramatical de un
    conector/particula (sin juicio de sentido, que es de GED-LEX-04).
- **Salidas:**
  - **Diagrama sintactico por niveles:** representacion indentada donde (a) la clausula principal de
    cada oracion va en el margen, (b) las subordinadas se anidan bajo ella con sangria creciente segun
    profundidad, (c) cada enlace muestra el conector/conjuncion que une los niveles, y (d) la relacion
    logica rotulada **de la taxonomia**.
  - **Proposicion portante + flujo del argumento:** por cada conjunto, cual proposicion lleva el peso
    (la principal a la que sirven las demas; en condicionales, la apodosis) y como las subordinadas la
    sostienen — el **esqueleto logico** del pasaje (estructura, no tesis teologica).
  - Cada clausula del diagrama cita su `[TXT]`/`[MOR]`; cada relacion logica rotulada va como
    inferencia `[INT:...]` apuntando al conector/parsing (`[MOR]`/`[TXT]`) que la justifica.
  - Marcas `[VERIFICAR]` y rotulo **provisional** donde el conector sea ambiguo o falte parsing;
    nodos cuya jerarquia quede indeterminada en un punto clave → escalable a HC2.

## Procedimiento
1. **Recibir insumos.** Tomar de GED-SIN-03 la segmentacion en clausulas (con nucleo verbal),
   el mapa de conectores y la cadena de dependencias, cada elemento ya tagueado `[TXT]`/`[MOR]`.
   Si una clausula clave carece de parsing → marcar `[VERIFICAR]` y NO inferir morfologia (Regla 1).
2. **Partir en proposiciones y fijar la principal.** Por cada oracion, aislar las proposiciones
   (idea verbal simple) e identificar la clausula independiente (nucleo verbal finito, sin
   subordinante que la rija); colocarla en el **nivel 0** (margen). Citar su `[TXT]`/`[MOR]`.
3. **Adscribir subordinadas a su regente.** Para cada clausula dependiente (relativa, participial,
   infinitiva, completiva, adverbial), determinar de QUE clausula depende segun la cadena de
   dependencias (paso 4 de GED-SIN-03) y anidarla bajo ella con **un nivel mas de sangria** que su
   regente. La sangria = profundidad de subordinacion, no orden de lectura.
4. **Rotular el enlace con su relacion (taxonomia).** Para cada arista regente→dependiente (o entre
   coordinadas), leer el conector/particula que la introduce (del mapa de conectores) y asignar UNA
   relacion de la **taxonomia** (coordinada / reafirmacion / declaracion distinta / contraste).
   Escribir el rotulo y **anclar la relacion a su `[MOR]`/`[TXT]`** (el conector que la senala). La
   asignacion es inferencia: etiquetar `[INT:...]`.
5. **Resolver coordinacion vs. subordinacion.** Clausulas unidas por coordinante van en el MISMO
   nivel (`[SERIE]`/`[PROGRESION]`/`[ALTERNATIVA]`); solo las regidas por subordinante bajan un nivel.
   No confundir yuxtaposicion sin conector con subordinacion: sin conector explicito, no inventar
   relacion → rotular provisional `[VERIFICAR]`.
6. **Verificar la arquitectura.** Releer el diagrama de arriba abajo: cada nivel debe colgar de un
   regente real; ningun enlace debe quedar sin conector citado ni sin relacion rotulada. Conector
   ambiguo (admite >1 relacion) o parsing faltante → relacion **provisional** + `[VERIFICAR]`; si la
   jerarquia de un nodo clave queda indeterminada, DETENER y escalar a HC2 (no forzar la estructura).
7. **Determinar la proposicion portante y el flujo del argumento.** Sobre el diagrama ya validado,
   señalar en cada conjunto cual proposicion lleva el **peso** (la principal a la que sirven las
   demas; en condicionales, la apodosis) y describir como las coordinadas/subordinadas la sostienen
   (el esqueleto logico: tesis → apoyos). Esto sigue siendo ESTRUCTURA derivada de los conectores y
   el parsing (`[INT]` anclado a `[MOR]`/`[TXT]`), **no** la tesis teologica (eso es F4).
8. **Entregar.** Diagrama por niveles + tabla de enlaces (regente, dependiente, conector, relacion,
   tag) + proposicion portante/flujo a GED-SYN-07 (F4). No concluir significado teologico desde la
   estructura; la skill entrega arquitectura y logica del argumento, no tesis.

## Guards / antifabricacion
- **Cubre M5 (morfologia/parsing fabricados):** ninguna clausula, conector ni relacion se rotula sin
  `[MOR]`/`[TXT]` que lo sostenga; parsing ausente → `[VERIFICAR]`, nunca relleno (Regla 1).
- **Separacion de procedencia (Regla 4):** el parsing citado es DATO (`[MOR]`); la asignacion de
  niveles, de relacion logica y de proposicion portante es INFERENCIA propia (`[INT:...]`) y va
  marcada como tal. No se presenta la jerarquia ni el flujo como si fueran el parsing.
- **Cada enlace cita su justificacion (Regla 3):** toda relacion rotulada apunta al conector/particula
  (`[MOR]`/`[TXT]`) que la respalda; un enlace sin conector citado es invalido.
- **No forzar la arquitectura:** conector ambiguo o yuxtaposicion sin particula → relacion
  **provisional** + `[VERIFICAR]`; indeterminacion en nodo clave → HALT y escalada a HC2.
- **La proposicion portante es estructura, no tesis:** se deriva del peso sintactico/logico (apodosis,
  clausula principal), no de una conclusion teologica; si exige decidir teologia, se deja a F4.
- **No invade otros lentes:** desambigua funcion gramatical con TOOL-LEX sin emitir juicio de sentido
  (eso es GED-LEX-04, vigilando M4) y no concluye teologia (eso es GED-SYN-07).
- **Soporta Regla 6 (sellado):** el diagrama, una vez validado en HC2, integra el dato comprobable y
  no se altera despues.

## Criterios de aceptacion (checkables)
- [ ] Existe un diagrama indentado donde cada clausula esta en un NIVEL explicito (principal en el
      margen; subordinadas con sangria creciente segun profundidad).
- [ ] Cada clausula del diagrama cita su `[TXT]`/`[MOR]`; cero clausulas sin procedencia.
- [ ] Cada enlace lleva (a) el conector que lo introduce y (b) una relacion rotulada **de la
      taxonomia** (coordinada / reafirmacion / declaracion distinta / contraste).
- [ ] Cada relacion rotulada esta etiquetada `[INT:...]` y apunta al `[MOR]`/`[TXT]` del conector que
      la justifica (ninguna relacion afirmada sin conector citado).
- [ ] Clausulas coordinadas comparten nivel; solo las regidas por subordinante bajan un nivel.
- [ ] Se identifica la **proposicion portante** de cada conjunto y se describe el flujo del argumento
      (tesis → apoyos), marcado `[INT:...]` y derivado de la estructura, sin concluir teologia.
- [ ] Todo conector ambiguo o ausente quedo con relacion **provisional** + `[VERIFICAR]`; cero
      relaciones inventadas para tapar un conector faltante.
- [ ] La jerarquia indeterminada en un nodo clave detuvo el paso y se escalo a HC2 (no se forzo).
- [ ] La salida es estructura sintactica + flujo del argumento; no contiene conclusion teologica,
      doctrinal ni aplicacion (esas son F4/F5/F6).
