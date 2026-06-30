# GEDEON 1.0 — PIPELINES Y FASES

Documento operativo del flujo de trabajo. Describe las **7 fases**, las **3 entradas**,
las **3 salidas**, los **5 checkpoints humanos** y el **GATE de SELLADO** en HC2.

> Idioma de trabajo: espanol. Las lenguas originales son dato citado.
> Este documento es arquitectura; no contiene exegesis ni datos lexicos.

---

## 1. Diagrama de las 7 fases

```
                         ENTRADA
            ┌───────────────┼───────────────┐
         A (pasaje)    B (tema)      C (transcripcion)
            └───────────────┼───────────────┘
                            │
                            ▼
   ┌──────────────────────────────────────────────────────────┐
   │ F1  Ingesta & Delimitacion                                │
   │     delimitar pericopa · clasificar genero · fijar metodo │
   └──────────────────────────────────────────────────────────┘
                            │
                       ◆ HC1  Alcance y pasaje  (Aprobar/Ajustar)
                            │
                            ▼
   ┌──────────────────────────────────────────────────────────┐
   │ F2  Ingesta de Corpus                                     │
   │     comentarios/lexicos provistos -> SSOT de referencia   │
   │     (procedencia + tiering T1/T2/T3)                      │
   └──────────────────────────────────────────────────────────┘
                            │
                            ▼
   ┌──────────────────────────────────────────────────────────┐
   │ F3  Exegesis — lentes en PARALELO sobre TEXTO BASE FIJO   │
   │     · contexto (historico-cultural-social)               │
   │     · sintaxis/gramatica                                  │
   │     · lexico/etimologia (guard anti-falacia: uso>raiz)    │
   │     · canon/referencias cruzadas                          │
   │     · comparador de comentarios (corre DESPUES)           │
   └──────────────────────────────────────────────────────────┘
                            │
                            ▼
   ┌──────────────────────────────────────────────────────────┐
   │ F4  Nucleo & SELLADO                                      │
   │     sintesis del "significado" -> DATO COMPROBABLE        │
   └──────────────────────────────────────────────────────────┘
                            │
                   ◆◆ HC2  Nucleo exegetico  (GATE CRITICO)
                       SELLA EL DATO COMPROBABLE  (Aprobar/Re-exegesis)
                            │
                            ▼
   ┌──────────────────────────────────────────────────────────┐
   │ F5  Reflexion teologica                                   │
   │     · neumatologia (marcada como reflexion)               │
   │     · contraste doctrinal AoG (alineacion/tension)        │
   └──────────────────────────────────────────────────────────┘
                            │
                       ◆ HC3  Estructura  (Aprobar/Modificar)
                            │
                            ▼
   ┌──────────────────────────────────────────────────────────┐
   │ F6  Empaque por pipeline                                  │
   │     pastoral/aplicacion + ramificacion:                  │
   │     ( data-to-class | data-to-report | data-to-sermon )  │
   └──────────────────────────────────────────────────────────┘
                            │
                            ▼
   ┌──────────────────────────────────────────────────────────┐
   │ F7  Ensamble & Verificacion                              │
   │     ensamblador · checklist de fallos (M1–M9, GATE)      │
   │     · coherencia + voz/registro                          │
   └──────────────────────────────────────────────────────────┘
                            │
                       ◆ HC4  Revision  (Aprobar/Corregir)
                            │
                       ◆ HC5  Entregable (Entregar/Revisar)
                            │
                            ▼
                        ENTREGABLE
                 (clase | informe | sermon)
```

Leyenda: `◆` checkpoint humano · `◆◆` gate critico de sellado.

---

## 2. Las tres ENTRADAS

### Entrada A — Pasaje / pericopa
El operador entrega un pasaje o rango de versiculos. F1 delimita la pericopa, clasifica el
genero y fija el metodo hermeneutico. Es la ruta directa.

### Entrada B — Tema / enfoque
El operador entrega un tema. En **HC1 GEDEON PROPONE** el set de pasajes candidatos
(con su genero y delimitacion); el operador aprueba o ajusta el set. A partir de ahi sigue
el flujo normal.

### Entrada C — Transcripcion de clase (RUTA INVERSA)
El operador entrega la transcripcion de una clase ya dictada. En vez de partir del texto,
GEDEON parte de lo que el docente **ya afirmo**:
1. **Extraer** las afirmaciones y los pasajes invocados por el docente.
2. **Verificar** cada afirmacion contra texto / lexico / canon (dato comprobable).
3. **Cazar errores** — aplica el mismo checklist de fallos (M1–M9).
4. **Reestructurar** la salida sobre el nucleo exegetico corregido.

La entrada C alimenta el **mismo nucleo** (F4) y el **mismo panel** de revision (F7) que
A y B; la diferencia es solo el punto de partida. En HC1, la entrada C presenta ademas la
reestructuracion propuesta y la lista de afirmaciones a verificar.

---

## 3. Las tres SALIDAS

Las tres ramifican del **nucleo exegetico SELLADO** (post-HC2). El empaque ocurre en F6.

| Pipeline | Incluye |
|---|---|
| **data-to-class** | objetivos de aprendizaje · progresion didactica · preguntas de discusion · hand-out |
| **data-to-report** | dossier exegetico completo · aparato de citas · lecturas alternativas · "mostrando el trabajo" |
| **data-to-sermon** | idea central (big idea) · bosquejo homiletico · ilustraciones (marcadas como tales) · aplicacion · llamado/apelacion · voz de predicador (anti-IA, opcionalmente calibrada con muestras del operador) |

---

## 4. Checkpoints humanos (HC1–HC5)

| HC | Fase | Que se revisa | Decision |
|---|---|---|---|
| **HC1** | tras F1 | Alcance y pasaje: pericopa/versiculos propuestos, genero, metodo. (Entrada B: set de pasajes. Entrada C: reestructuracion + afirmaciones a verificar.) | Aprobar / Ajustar |
| **HC2** | tras F4 | **Nucleo exegetico (GATE CRITICO):** dossier de significado (contexto, sintaxis, lexico, canon, comparacion de comentarios). **SELLA EL DATO COMPROBABLE.** | Aprobar / Re-exegesis |
| **HC3** | tras F5 | Estructura: outline de la salida (clase/informe/sermon). | Aprobar / Modificar |
| **HC4** | en F7 | Revision: coherencia + contraste doctrinal + checklist de fallos + reporte de tension. | Aprobar / Corregir |
| **HC5** | salida F7 | Entregable: documento final. | Entregar / Revisar |

---

## 5. Mapa fase -> agentes

| Fase | Agentes |
|---|---|
| (orquestacion/estado, todas) | GED-ORC-00 (host) · GED-STM-00 (estado/snapshots) |
| **F1** Ingesta & Delimitacion | GED-ING-01 (delimitacion + router hermeneutico genero->metodo) |
| **F2** Ingesta de Corpus | GED-COR-01 (SSOT de referencia, procedencia+tiering) |
| **F3** Exegesis (lentes ∥) | GED-EXE-02 (contexto) · GED-SIN-03 (sintaxis) · GED-LEX-04 (lexico, guard anti-falacia) · GED-CAN-05 (canon/refs) · GED-COM-06 (comparador, corre DESPUES de los lentes) |
| **F4** Nucleo & SELLADO | GED-SYN-07 (sintetizador del nucleo; se sella en HC2) |
| **F5** Reflexion teologica | GED-NEU-08 (neumatologico) · GED-DOC-09 (contraste doctrinal AoG, revisor NO censor) |
| **F6** Empaque | GED-PAS-10 (pastoral/aplicacion) · GED-HOM-11 (homiletico, solo sermon) |
| **F7** Ensamble & Verificacion | GED-ASM-12 (ensamblador) · GED-VER-13 (verificador + checklist, GATE) · GED-COH-14 (coherencia + voz) |

---

## 6. El GATE de SELLADO en HC2 (Regla Inquebrantable 6)

**Que se sella y que sigue discutible.**

### Se SELLA en HC2 — el DATO COMPROBABLE
Tras la aprobacion de HC2 no se altera:
- texto biblico (original + versiones provistas),
- morfologia / parsing,
- lexico (Strong / Vine),
- referencias cruzadas,
- citas textuales (palabra por palabra) de comentarios.

Regimen de cero invencion. **El dato no se discute; se cita.**

### Sigue DISCUTIBLE despues de HC2 — la INTERPRETACION
- conclusiones exegeticas, sintesis teologica,
- neumatologia (F5),
- contraste doctrinal (F5),
- aplicacion / pastoral (F6),
- homiletica (F6).

Razonada y trazable; **NO es "hecho"**. Cada afirmacion cita su dato comprobable
(`[TXT]`/`[MOR]`/`[LEX]`/`[XREF]`/`[COM]`) y declara su movimiento hermeneutico (`[INT]`).

### Matiz importante: texto base fijo vs. nucleo sellado
No confundir dos cosas distintas:

1. **Texto base FIJO (entra a F3):** la pericopa + versiones + morfologia provista. Los
   lentes de F3 **operan sobre este material ya fijo** — no lo inventan ni lo alteran; lo
   leen, lo parsean y lo citan. Este insumo es estable desde F2/F3.

2. **NUCLEO exegetico SELLADO (sale de F4):** la **sintesis del significado** producida
   por los lentes. Esto **recien se sella en HC2** (al cierre de F4), no antes. Hasta HC2
   las conclusiones de los lentes son revisables; el operador puede ordenar **Re-exegesis**.

En una linea: **el texto base se trabaja fijo desde F3; el significado se sella en HC2.**
Despues del sello, la interpretacion se discute aguas abajo (F5–F7); el dato comprobable, no.

---

## 7. Capacidades v1.1–v1.3 — donde entran en el flujo

Cuatro mejoras de profundidad, ancladas a fases concretas y adaptadas a cada salida.

**En F3 (Exegesis):**
- **Sintaxis por niveles** (`GED-SIN-03` + `SK-SIN-001`): ademas del parsing, un **diagrama jerarquico por niveles** (clausula principal -> subordinadas -> conectores -> relacion logica).
- **Profundidad historico-cultural** (`GED-EXE-02`): **quienes** eran los destinatarios, la **ocasion** del libro y el **contexto del capitulo**, con fuentes de trasfondo del corpus; `[VERIFICAR]` lo no soportado.
- **Comparacion critica** (`GED-COM-06` + `SK-COM-001`): una **matriz** + convergencias/**divergencias** + **por que** divergen + **evaluacion**, no una lista.

**En F5 (Reflexion teologica):**
- **Conflicto doctrinal + lecturas paralelas** (`GED-DOC-09` + `SK-CONF-001`): detecta el texto dificil del pasaje, expone las **lecturas paralelas por tradicion** (mesianica, adventista, reformada, luterana, dispensacional...) con su razon, y explica desde el corpus; `[VERIFICAR]` lo sin fuente. No impone postura.

**Adaptacion por pipeline (F6):**

| Pipeline | Comparacion critica | Historico-cultural | Sintaxis por niveles | Conflicto + lecturas paralelas |
|---|---|---|---|---|
| **data-to-report** | matriz + evaluacion completa | seccion de trasfondo completa | diagrama completo | dossier de tradiciones con razon y fuente |
| **data-to-class** | tabla simplificada de posturas | trasfondo didactico | diagrama simplificado | **el conflicto como pregunta de discusion** |
| **data-to-sermon** | la lectura mejor apoyada + por que | una pincelada viva del trasfondo | (interno; no se muestra) | **manejo pastoral** del conflicto, honesto |

**Fuentes abiertas y oficiales (v1.2):** en F2/F5, GEDEON puede recuperar y citar fuentes de **acceso abierto** y **sitios oficiales** de iglesias (`TOOL-WEB` / `SK-WEB-001`; tags `[WEB]`/`[OFI]`, tier T4) para **reducir `[VERIFICAR]`** y fundamentar las lecturas paralelas por tradicion con la postura oficial de cada iglesia. Siempre con URL + fecha; nunca se inventa; solo acceso abierto/oficial.

**Estilo de `report` y `class` (v1.2):** NARRATIVO, PEDAGOGICO, EJECUTIVO — prosa que ensena y fluye, como a un alumno, sin diluir la procedencia ni el rigor.

**Refuerzos v1.3 — donde entran:**
- **Aplicacion (F6, `GED-PAS-10`):** la seccion de aplicacion responde la **intencion autorial** hacia los destinatarios originales (¿que buscaba el autor cambiar/animar en su diario vivir?) y se ordena en dos ejes — **VERTICAL** (relacion con Dios) y **HORIZONTAL** (vida cotidiana/humana). **No se fuerza** donde el texto no la da. `report`/`class` la desarrollan narrativamente; `sermon` la integra al llamado.
- **Sintaxis por niveles (F3, `SK-SIN-001`):** el diagrama usa el metodo *phrasing / sentence-flow* + la **taxonomia de relaciones** de bracketing/arcing y marca la **proposicion portante** y el flujo del argumento.
- **Comparacion GENEROSA (F3, `GED-COM-06`):** amplitud de voces (>=3–4 posturas cuando el corpus lo permite, no la pareja minima), con discusion narrativa.
- **Barrido rico (F2/F3, `SK-BAR-001`):** materia prima **multi-ancla** (bloque de discusion + contexto, no la linea suelta del versiculo) — para que la comparacion y la exegesis sean ricas, no superficiales.

**Refuerzo v1.4 — resolver, no puntear (`[VERIFICAR]` = ultimo recurso, M10):** en F3 (contexto/lexico) y F5 (tradiciones), antes de marcar `[VERIFICAR]` se AGOTA la resolucion — leer la **introduccion** del comentario (trasfondo de destinatarios/ocasion) y los **lexicos** (Strong/Vine; OCR si escaneado), **fetchear** abierto/oficial para las posturas de las tradiciones (la web basta), y **afirmar con sintesis `[INT]`** los hechos bien establecidos. F7 (`SK-VFY-001`) marca como **defecto** el entregable saturado de `[VERIFICAR]`. Sigue prohibido inventar cita/texto (R1).

**Refuerzo v1.5 — F7 es gate de entrega INNEGOCIABLE + numeracion de citas (modo M10b):** ningun entregable se presenta como final/limpio sin que **F7 (`SK-VFY-001`) haya corrido y dado PASA** (0 hallazgos de severidad alta) — el orquestador no se salta F7. Antes de F7, el **ensamblador** confirma que cada cita usa la pagina **LITERAL** del dossier/PDF (nunca el nº de LINEA del extracto ni una pagina impresa inferida) y que el documento no contiene **afirmaciones de ausencia falsas** ni **contradicciones internas**. El **barrido es cache, no frontera**: si un dato falta en el dossier, se lee el PDF completo (manifiesto + PDF) antes de puntear; las citas heredadas de un nucleo/version previa se re-cotejan en este run.
