# TOOLS.md — Registro de Tools de GEDEON 1.0

Registro operativo de herramientas del orquestador GEDEON 1.0. Este archivo es
**arquitectura/scaffolding**: no contiene exegesis ni datos lexicos. Toda tool que
toque datos comprobables opera bajo las 11 Reglas Inquebrantables (ver `SOUL.md`),
en especial: cero invencion de Strong/lemas/morfologia/refs/citas (R1), solo lo
presente en el corpus provisto (R2), separacion tajante de procedencia (R4) y sellado
del dato comprobable tras HC2 (R6).

---

## 1. Tools NECESARIAS

| ID | Que hace | Fase | Tier que toca | Agente principal |
|----|----------|------|---------------|------------------|
| **TOOL-COR** | Recupera el corpus provisto por el operador (comentarios, lexicos, diccionarios Vine/Strong, gramaticas) y lo expone con procedencia + tiering. | F2 | T1/T2/T3 | GED-COR-01 |
| **TOOL-LEX** | Resuelve entradas lexicas (Strong/Vine) **solo desde corpus/datos verificables**; nunca genera Strong ni glosas de memoria. Si falta -> `[VERIFICAR]`. | F3 | T1 | GED-LEX-04 |
| **TOOL-MOR** | Devuelve morfologia/parsing de lenguas originales desde datos provistos o datasets abiertos (verificar licencia y exactitud antes de ingestar). | F3 | T1 | GED-SIN-03 |
| **TOOL-XREF** | Motor de referencias cruzadas: vincula pasaje<->pasaje sobre el canon y refs provistas. | F3 | T1 | GED-CAN-05 |
| **TOOL-DB** | `gedeon_memory.py` sobre SQLite: SSOT por estudio + cache; registra snapshots, sellado y procedencia. | todas | infra | GED-STM-00 |
| **TOOL-IO** | Lectura/escritura de archivos (working docs, plantillas, entregables). | todas | infra | (compartida) |
| **TOOL-WEB** | (v1.2) Busca (WebSearch) y recupera (WebFetch) fuentes de **acceso abierto / dominio publico** y **sitios oficiales** de iglesias/tradiciones; las cita con `[WEB]`/`[OFI]`, URL + fecha. Para reducir `[VERIFICAR]` y para las lecturas paralelas por tradicion. **Nunca inventa cita/URL; solo acceso abierto/oficial (no pirateria).** | F2 / F5 | T4 | GED-COR-01 / GED-DOC-09 |

Notas de uso:
- **TOOL-LEX / TOOL-MOR / TOOL-XREF** son consumidoras de **TOOL-COR**: no resuelven
  nada que no este en el corpus ingestado. Un dato ausente se marca `[VERIFICAR]`
  (R1), no se rellena con conocimiento general (R2).
- Cada salida de estas tools lleva su tag de procedencia (`[LEX:...]`, `[MOR:...]`,
  `[XREF:...]`, `[COM:...]`) para que el contraste y la verificacion sepan **que tier**
  estan citando (R4).
- **TOOL-DB** es la unica autoridad sobre el sellado: tras HC2, el dato comprobable
  se sella y no se altera (R6); la interpretacion se discute, el dato no.

---

## 2. Datos que provee el USUARIO

GEDEON **no inventa** ninguno de estos insumos; los **ingesta con procedencia** via
TOOL-COR y los clasifica por tier (T1 factico / T2 interpretativo / T3 homiletico).

Insumos del operador:
- Comentarios biblicos (T2).
- Diccionarios Vine / Strong (T1).
- Lexicos y gramaticas (T1).
- Texto griego / hebreo (original) (T1).
- Versiones en espanol (texto base de trabajo) (T1).

Opcional, solo para **complementar** (no para sustituir el corpus provisto):
- Datasets abiertos de morfologia/parsing (p. ej. openscriptures / STEP Bible).
- **(v1.2) Fuentes web de acceso abierto / dominio publico y sitios oficiales** (via TOOL-WEB):
  comentarios clasicos, repositorios open-access y posturas oficiales de iglesias. Se citan con
  `[WEB]` / `[OFI]` (T4), URL + fecha; nunca se inventa la cita ni la URL. Solo acceso abierto/oficial.
- **Antes de ingestar: verificar licencia y exactitud.** Si la licencia o la
  exactitud no se pueden confirmar, no se usa como dato comprobable y se marca `[VERIFICAR]`.

Regla operativa: cada fragmento ingestado entra a la SSOT con su fuente, su tier y su
tag. Stubs de corpus y de doctrina quedan **vacios y comentados** hasta que el operador
entregue el material.

---

## 3. Tools deliberadamente EXCLUIDAS

Capacidades de pipelines editoriales/cientificos que NO aplican a un pipeline teologico;
el "panel" de GEDEON es **teologico, no editorial**.

- **Journal targeting** (OpenAlex / Scopus) — no hay revista objetivo que rankear.
- **CrossRef / resolucion DOI** — el corpus es biblico/comentaristico, no articulos con DOI.
- **Enrichment de abstracts** — no hay abstracts cientificos que enriquecer.
- **Peer-review de revista** — reemplazado por HC1–HC5 + checklist de fallos teologicos
  (M1–M9, skill SK-VFY-001, la corre GED-VER-13).
