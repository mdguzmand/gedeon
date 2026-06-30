# GEDEON 1.0 — Registro de Skills (SKILLS_REGISTRY.md)

Inventario operativo de las 15 skills del enjambre GEDEON. Este registro es un indice:
la definicion detallada de cada skill (procedimiento, entradas/salidas, criterios de
exito, tags de procedencia que produce o consume) vive en `skills/SK-*/SKILL.md`.

Las skills no sustituyen a las 11 Reglas Inquebrantables (`SOUL.md`); las ejecutan.
Cualquier hallazgo de `SK-VFY-001` DETIENE el pipeline y lo resuelve el agente redactor
correspondiente, no el verificador.

---

## Tabla de skills

| SK-ID        | Nombre                                                          | Categoria        | Agente que la ejecuta | Fase / Gate            |
|--------------|----------------------------------------------------------------|------------------|-----------------------|------------------------|
| SK-PROV-001  | separacion-de-procedencia                                      | Procedencia      | GED-STM-00            | Transversal (F1–F7)    |
| SK-EXT-001   | extraccion-textual del texto original                          | Dato comprobable (T1) | GED-COR-01            | F2                     |
| SK-BAR-001   | barrido-rico-de-corpus (multi-ancla · bloque · contexto)       | Recuperacion     | GED-COR-01 / GED-COM-06 | F2 / F3              |
| SK-WEB-001   | busqueda-y-cita-de-fuentes-web-y-oficiales                      | Dato comprobable (T4) | GED-COR-01 / GED-DOC-09 | F2 / F5              |
| SK-LEX-001   | lookup-lexico-verificado (guard anti-falacia)                  | Dato comprobable (T1) | GED-LEX-04            | F3                     |
| SK-XREF-001  | referencias-cruzadas-canonicas                                 | Dato comprobable (T1) | GED-CAN-05            | F3                     |
| SK-SIN-001   | analisis-sintactico-por-niveles                                | Dato comprobable / analisis | GED-SIN-03      | F3                     |
| SK-COM-001   | comparacion-critica-de-comentarios                             | Dato comprobable (T2) + analisis | GED-COM-06   | F3                     |
| SK-EXE-001   | sintesis-del-nucleo-exegetico                                  | Nucleo / Sellado | GED-SYN-07            | F4 / HC2 (GATE)        |
| SK-DOC-001   | contraste-doctrinal                                            | Interpretacion   | GED-DOC-09            | F5                     |
| SK-CONF-001  | conflicto-doctrinal-y-lecturas-paralelas                       | Interpretacion   | GED-DOC-09            | F5                     |
| SK-HOM-001   | estructura-homiletica                                          | Empaque (sermon) | GED-HOM-11            | F6 (sermon)            |
| SK-DID-001   | estructura-didactica                                           | Empaque (clase)  | GED-ASM-12            | F6 (clase)             |
| SK-VFY-001   | verificacion-de-integridad + checklist-de-fallos-teologicos    | Verificacion     | GED-VER-13            | F7 / HC4 (GATE)        |
| SK-VOZ-001   | coherencia-y-voz (anti-IA, voz de predicador)                  | Voz / Registro   | GED-COH-14            | F7                     |

---

## Proposito por skill

- **SK-PROV-001 — separacion-de-procedencia**
  Mantiene la separacion tajante de procedencia (Regla 4): etiqueta y custodia los tags
  `[TXT]` / `[MOR]` / `[LEX]` / `[XREF]` / `[COM]` / `[DOC]` / `[INT]` en los working docs,
  y garantiza que ninguna afirmacion interpretativa `[INT]` quede sin apuntar a su dato comprobable.

- **SK-EXT-001 — extraccion-textual del texto original**
  Extrae el texto biblico (original y versiones provistas) de forma textual (palabra por palabra), sin parafrasear
  ni completar; produce el dato comprobable T1 que se cita en `[TXT]` y se sella tras HC2.

- **SK-BAR-001 — barrido-rico-de-corpus** *(v1.3)*
  Barrido RICO (no superficial) de los PDF del corpus: localizacion **multi-ancla** (encabezado de seccion,
  versiculo, frase distintiva, lema, refs internas) del **bloque completo** de discusion de cada obra sobre el
  locus, con su contexto circundante —no la linea suelta del versiculo—, de-duplicado en un dossier por obra.
  Es la materia prima de la comparacion critica (SK-COM-001/GED-COM-06). Selectivo por libro; obras no
  OCR-izadas quedan no citables.

- **SK-WEB-001 — busqueda-y-cita-de-fuentes-web-y-oficiales** *(v1.2)*
  Busca (WebSearch) y recupera (WebFetch) fuentes de **acceso abierto / dominio publico** y **sitios
  oficiales** de iglesias, y las cita con `[WEB]` / `[OFI]` (tier T4), URL + fecha. Reduce `[VERIFICAR]`
  yendo a buscar; **nunca inventa cita ni URL**; solo fuentes abiertas/oficiales (no pirateria). Fuente
  preferida para las lecturas paralelas por tradicion (postura de cada iglesia en sus palabras).

- **SK-LEX-001 — lookup-lexico-verificado (guard anti-falacia)**
  Resuelve consultas lexicas (Strong/Vine y lexicos provistos) solo contra el corpus,
  marcando `[VERIFICAR]` lo no verificable; aplica el guard anti-falacia (uso > etimologia,
  Reglas 7 y M4/M6) para que el sentido venga del uso en contexto.

- **SK-XREF-001 — referencias-cruzadas-canonicas**
  Genera y verifica referencias cruzadas dentro del canon (`[XREF]`), reportando contexto
  canonico sin forzar prooftexting ni descontextualizacion (M2).

- **SK-COM-001 — comparacion-critica-de-comentarios**
  Ingesta comentarios (T2) con cita textual y procedencia (`[COM:Autor_anio_pNNN]`), y los
  **confronta**: agrupa por postura, marca convergencias/**divergencias** y **por que** divergen,
  **evalua** cual lectura tiene mejor apoyo, y entrega una **matriz** de comparacion. No enumera;
  alimenta el entendimiento del pasaje. Sin comentarios fantasma (M5).

- **SK-SIN-001 — analisis-sintactico-por-niveles**
  Produce, ademas del parsing, un **diagrama jerarquico por niveles** (clausula principal,
  subordinadas, conectores y la relacion logica condicion->consecuencia/causa/contraste),
  revelando la arquitectura y la logica de la oracion.

- **SK-EXE-001 — sintesis-del-nucleo-exegetico**
  Sintetiza el "significado" del pasaje a partir de los lentes (contexto, sintaxis, lexico,
  canon, comentarios); produce el nucleo exegetico que se SELLA en HC2 (F4).

- **SK-DOC-001 — contraste-doctrinal**
  Reporta alineacion o tension del nucleo con la confesion AoG citando el articulo
  confesional (`[DOC]`), como revisor y no como censor: el contraste no fuerza el texto
  (Reglas 8 y 10; evita conflacion doctrinal M7).

- **SK-CONF-001 — conflicto-doctrinal-y-lecturas-paralelas**
  **Detecta** los textos dificiles que un pasaje suscita y **expone las lecturas paralelas** de las
  tradiciones que activa (mesianica, adventista, reformada, luterana, dispensacional; ceremonial/
  civil/moral; estatus-de-pacto vs. regla-de-vida), con su razon y su base, explicandolas **desde el
  corpus**. `[VERIFICAR]` toda postura sin fuente; **no impone** postura. Operacionaliza la Regla 10
  a nivel de tradiciones.

- **SK-HOM-001 — estructura-homiletica**
  Estructura el sermon a partir del nucleo sellado: idea central (big idea), bosquejo,
  ilustraciones (marcadas como tales), aplicacion y llamado, sin sobre-aplicacion (M8).

- **SK-DID-001 — estructura-didactica**
  Estructura la clase desde el nucleo sellado: objetivos de aprendizaje, progresion,
  preguntas de discusion y hand-out, manteniendo significado antes que significancia.

- **SK-VFY-001 — verificacion-de-integridad + checklist-de-fallos-teologicos (gate)**
  Corre la verificacion de integridad de procedencia y el checklist de fallos teologicos
  (M1–M9); cualquier hallazgo DETIENE el pipeline. Es el gate de HC4 y NO redacta la
  correccion: la deriva al agente redactor correspondiente.

- **SK-VOZ-001 — coherencia-y-voz (anti-IA, voz de predicador)**
  Asegura coherencia interna y un registro/voz consistente (anti-IA; voz de predicador
  opcionalmente calibrada con muestras del operador), sin alterar los datos sellados (solo lectura).

---

## Puntero a definiciones detalladas

Cada skill se documenta por extenso en su propio archivo:

```
skills/SK-PROV-001/SKILL.md
skills/SK-EXT-001/SKILL.md
skills/SK-BAR-001/SKILL.md
skills/SK-LEX-001/SKILL.md
skills/SK-XREF-001/SKILL.md
skills/SK-COM-001/SKILL.md
skills/SK-EXE-001/SKILL.md
skills/SK-DOC-001/SKILL.md
skills/SK-HOM-001/SKILL.md
skills/SK-DID-001/SKILL.md
skills/SK-VFY-001/SKILL.md
skills/SK-VOZ-001/SKILL.md
skills/SK-SIN-001/SKILL.md
skills/SK-CONF-001/SKILL.md
skills/SK-WEB-001/SKILL.md
```

Patron general: `skills/SK-*/SKILL.md`.
