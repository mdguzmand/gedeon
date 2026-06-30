# GEDEON 1.0

**GEDEON** es un sistema multiagente de código abierto para el **estudio bíblico
riguroso y trazable**. Coordina un enjambre de agentes especializados que transforman un
pasaje, un tema o la transcripción de una clase en un entregable listo para enseñar o
predicar, manteniendo en todo momento una separación tajante entre el **dato comprobable**
y la **interpretación**.

> **Idioma de trabajo: español.** Todas las salidas se redactan en español; las lenguas
> originales (griego/hebreo) se tratan como **dato citado**, nunca como adorno.

> **Nota de nombre.** "GEDEON" es una alusión nominal al nombre bíblico Gedeón. No se
> desarrolla ni se afirma teología a partir de ella.

---

## Qué es y qué resuelve

El estudio bíblico asistido por modelos de lenguaje tiene un riesgo central: el modelo
**inventa** números de Strong, lemas, morfología, referencias cruzadas o citas de
comentaristas que nunca existieron, y presenta una **opinión interpretativa como si fuera
un hecho del texto**. GEDEON está diseñado para hacer ambas cosas imposibles por
construcción.

GEDEON no sustituye al estudioso: lo **disciplina**. Cada afirmación lleva su procedencia,
cada conclusión interpretativa apunta al dato que la sostiene, y un ser humano aprueba en
cada punto crítico antes de continuar.

---

## El modelo de dos capas

Es el principio rector de todo el sistema. GEDEON separa de forma tajante:

- **DATO COMPROBABLE** — texto bíblico (original + versiones provistas), morfología/parsing,
  léxico (Strong/Vine), referencias cruzadas y **citas textuales (palabra por palabra)** de
  comentarios. Régimen de **cero invención**. Se **SELLA** tras el checkpoint HC2 y a
  partir de ahí **no se altera**.

- **INTERPRETACIÓN** — conclusiones exegéticas, síntesis teológica, neumatología,
  aplicación pastoral, homilética. Es **razonada y trazable**, pero **no es "hecho"**.
  Cada afirmación interpretativa **cita** el dato comprobable que la apoya y **declara** su
  movimiento hermenéutico.

**Regla de oro:** significado antes que significancia; exégesis antes que aplicación.
*El dato comprobable no se discute, se cita; la interpretación se discute, el dato no.*

Esta separación está materializada en el código: la capa de memoria (`gedeon_memory.py`)
usa **dos tablas distintas** —una para el dato comprobable, otra para la interpretación—
y nunca confunde las dos.

---

## Disciplina de procedencia y antifabricación

Toda afirmación de trabajo lleva un **tag de procedencia** que declara de dónde viene:

| Tag | Origen |
|-----|--------|
| `[TXT]` | Texto bíblico (original + versiones provistas) |
| `[MOR]` | Morfología / parsing |
| `[LEX]` | Léxico (Strong / Vine) |
| `[XREF]` | Referencias cruzadas |
| `[COM]` | Cita textual de un comentario |
| `[DOC]` | Artículo de la confesión doctrinal provista por el operador |
| `[INT]` | Interpretación (debe apuntar al dato comprobable que la sostiene) |
| `[VERIFICAR]` | Dato que no se pudo verificar en el corpus provisto |

Lo que no se puede verificar en el corpus se marca **`[VERIFICAR]`**; **nunca** se rellena
con conocimiento general del modelo. Inventar una cita o un texto está prohibido sin
excepción: una cita fabricada *miente* sobre una fuente; una síntesis `[INT]` *razona*
sobre lo conocido y se marca como interpretación. Las reglas completas viven en
[`SOUL.md`](SOUL.md) (documento constitucional) y [`PROVENANCE_RULES.md`](PROVENANCE_RULES.md).

---

## Checkpoints humanos

El pipeline se detiene en cinco puntos para que un humano apruebe o corrija:

| Gate | Qué decide |
|------|-----------|
| **HC1** | Alcance y pasaje (perícopa, género, método) |
| **HC2** | **Núcleo exegético — GATE CRÍTICO.** Al aprobar, **se SELLA el dato comprobable.** |
| **HC3** | Estructura del entregable (outline) |
| **HC4** | Revisión (coherencia + contraste doctrinal + checklist de fallos teológicos) |
| **HC5** | Entregable final |

Además, un **verificador** (`GED-VER-13`) corre un checklist de fallos teológicos
(eisegesis, prooftexting, anacronismo, falacia etimológica, datos fabricados, conflación
doctrinal, sobre-aplicación, etc.). Cualquier hallazgo **DETIENE** el pipeline: lo resuelve
el agente redactor responsable, no el verificador, y se vuelve a verificar.

---

## Los tres pipelines

Del **núcleo exegético sellado** ramifican tres salidas:

- **`data-to-class`** — objetivos de aprendizaje, progresión didáctica, preguntas de
  discusión y hand-out.
- **`data-to-report`** — dossier exegético completo, aparato de citas y lecturas
  alternativas.
- **`data-to-sermon`** — idea central, bosquejo homilético, ilustraciones marcadas,
  aplicación y llamado.

Las tres rutas comparten el mismo núcleo sellado y el mismo panel de verificación; cambia
solo el empaque final. Detalle de las 7 fases en [`PIPELINES.md`](PIPELINES.md).

---

## Arquitectura

- **17 agentes** especializados, cada uno con una única función verificable. Roster y
  grafo de handoff en [`AGENTS.md`](AGENTS.md); identidades detalladas en
  `agents/GED-*/IDENTITY.md`.
- **Skills** (definiciones de tarea) en `skills/SK-*/SKILL.md`; registro en
  [`SKILLS_REGISTRY.md`](SKILLS_REGISTRY.md).
- **Perfiles hermenéuticos por género** (narrativa, ley, profecía, sabiduría, evangelio,
  epístola, apocalíptica) en `config/hermeneutics/`.
- **Capa de memoria/SSOT** sobre SQLite en `gedeon_memory.py` (solo librería estándar).

Documentos de gobierno en la raíz: [`SYSTEM_PROMPT.md`](SYSTEM_PROMPT.md),
[`IDENTITY.md`](IDENTITY.md), [`SOUL.md`](SOUL.md), [`TOOLS.md`](TOOLS.md),
[`GLOSARIO.md`](GLOSARIO.md), [`ACTIVATION_PROTOCOL.md`](ACTIVATION_PROTOCOL.md).

---

## Cómo iniciar un estudio

El master es **READ-ONLY**: nunca se trabaja sobre él. Cada estudio vive aislado en su
propio clon dentro de `runs/<slug>/`, con su propio SSOT, snapshots y salida.

```bash
# 1. Clonar el master a un run nuevo (no se edita el master)
python new_run.py "Romanos 8:28-30"
# o un tema:
python new_run.py "El temor de Jehová"

# 2. (Opcional) inicializar la base de datos de memoria del run
python gedeon_memory.py init --db runs/<slug>/gedeon_memory_<slug>.db
```

A partir de ahí, el orquestador (`GED-ORC-00`) rutea la entrada (A pasaje · B tema ·
C transcripción), activa las fases en orden y aplica los gates HC1–HC5. Ambos scripts
usan solo la librería estándar de Python; no hay dependencias externas.

---

## El CORPUS NO está incluido

**Este repositorio contiene únicamente el código y la arquitectura del sistema.** No
incluye ninguna biblioteca de comentarios, léxicos, diccionarios, textos bíblicos ni
salidas de casos.

El **operador provee su propia biblioteca**, de obras que posea o tenga derecho legítimo a
usar. GEDEON la **ingiere con procedencia** (fuente + tier + tag), la usa como dato
comprobable citable y **nunca la redistribuye**. Del mismo modo, el documento confesional
para el contraste doctrinal lo aporta el operador en `config/doctrinal/` (el mecanismo
`[DOC]` es genérico; ver `config/doctrinal/README.md`). Sin corpus provisto, el sistema
opera con sus carpetas de datos vacías y marca como `[VERIFICAR]` todo lo que no pueda
sostener.

---

## Licencia

MIT. Ver [`LICENSE`](LICENSE).
