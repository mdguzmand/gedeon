# SK-WEB-001 — busqueda-y-cita-de-fuentes-web-y-oficiales

> **Categoria:** Dato comprobable (T4) · **La ejecuta:** GED-COR-01, GED-DOC-09 · **Fase/Gate:** F2, F5

## Proposito
Habilitar que GEDEON **busque (WebSearch)**, **recupere (WebFetch)** y **cite** fuentes de
**acceso abierto / dominio publico** y **sitios oficiales de iglesias**, anclando cada postura o
cita a una URL real con fecha de acceso. Resuelve el riesgo de afirmar desde conocimiento general
cuando el corpus del operador no cubre algo: en vez de dejar un hueco, GEDEON **va a buscar** una
fuente real y citable, reduciendo `[VERIFICAR]` al minimo. Dos usos canonicos:
- **F2 (ingesta):** ampliar el SSOT de referencia con comentarios clasicos de dominio publico
  (Calvino, Matthew Henry, JFB, Barnes) y estudios open-access, etiquetados `[WEB:...]`, tier T4.
- **F5 (reflexion / contraste doctrinal):** para lecturas paralelas por tradicion, tomar la postura
  de cada iglesia **en SUS palabras** desde su **sitio oficial**, etiquetada `[OFI:...]`, tier T4.

La columna antifabricacion **se mantiene intacta**: solo se cita lo que se fetcheo de verdad.

## Cuando se invoca
- **F2 (ingesta de corpus), por GED-COR-01:** al detectar un vacio en el corpus del operador que
  pueda cubrirse con comentario de dominio publico o estudio open-access; se busca, se fetchea y se
  registra como fuente `[WEB:...]` T4 en el SSOT de referencia.
- **F5 (reflexion / contraste doctrinal), por GED-DOC-09:** al construir lecturas paralelas por
  tradicion (Asambleas de Dios, adventistas, catolicismo, Testigos de Jehova, mormones/SUD, judaismo
  mesianico, etc.), se recupera la postura desde el sitio oficial de cada tradicion `[OFI:...]` T4,
  complementada con estudios open-access `[WEB:...]`.
- En cualquier punto donde un agente fuera a afirmar algo no presente en el corpus del operador y
  exista una fuente abierta/oficial verificable que lo respalde (en lugar de dejar `[VERIFICAR]`).

## Entradas -> Salidas
- **Entradas:**
  - Pregunta / vacio concreto a cubrir (un sentido, una postura doctrinal, una lectura de pasaje).
  - Tradicion(es) objetivo (para `[OFI]`) y/o tema exegetico (para `[WEB]`).
  - Politica de fuentes: solo acceso abierto / dominio publico / sitio oficial.
- **Salidas:**
  - Cita o postura **verbatim** extraida de la pagina fetcheada, con su tag de procedencia:
    - `[WEB:titulo_url]` — acceso abierto / dominio publico, tier **T4**.
    - `[OFI:iglesia_url]` — sitio oficial de la tradicion (su postura en sus palabras), tier **T4**.
  - Metadato obligatorio por cita: **URL completa + fecha de acceso (AAAA-MM-DD)**.
  - Si no se halla fuente abierta/oficial valida: marca **`[VERIFICAR]`** (no se inventa nada).

## Procedimiento
1. **Formular la consulta.** Convertir el vacio en una query precisa (autor + pasaje + tema, o
   nombre de la tradicion + "postura oficial" + doctrina). Definir si el objetivo es `[WEB]`
   (estudio/comentario abierto) u `[OFI]` (postura de una tradicion).
2. **Buscar (WebSearch) priorizando la fuente correcta:**
   - Para postura de una tradicion -> **sitio oficial** primero (ag.org, adventist.org,
     vatican.va / Catecismo, jw.org, churchofjesuschrist.org, etc.).
   - Para exegesis/comentario -> repositorios de **dominio publico / acceso abierto**
     (CCEL, StudyLight, BibleHub, archive.org; journals open-access).
3. **Fetchear (WebFetch) la pagina real** y **extraer verbatim** la postura o cita relevante
   (palabra por palabra; sin parafrasear como si fuera dato). Confirmar que la URL resuelve y que
   el contenido citado **existe en esa pagina**.
4. **Registrar la cita** con su tag y metadato:
   - `[WEB:titulo_url]` o `[OFI:iglesia_url]`, **tier T4**, **URL completa**, **fecha de acceso**.
   - Para lecturas paralelas: una `[OFI]` por tradicion, en sus propias palabras, sin fundirlas.
5. **Si no se halla** fuente de acceso abierto / dominio publico / oficial que respalde el punto,
   **marcar `[VERIFICAR]`** y, si corresponde, registrar el vacio en `negative_space`. No rellenar
   con conocimiento general ni con una URL no verificada.
6. **Separar procedencia.** Las fuentes T4 `[WEB]`/`[OFI]` quedan etiquetadas como tales y **no se
   mezclan** con el corpus del operador (`[TXT]`/`[LEX]`/`[COM]`/`[DOC]`) ni se presentan como dato
   exegetico interno; toda `[INT]` que se apoye en ellas debe referenciarlas explicitamente.

## Guards / antifabricacion
- **Fetch real obligatorio:** ninguna cita `[WEB]`/`[OFI]` se registra sin haber fetcheado la URL y
  verificado que el contenido citado aparece en ella; prohibido citar desde conocimiento general
  (cubre M5: citas/URL fabricadas).
- **Nunca inventar cita ni URL:** si la busqueda no halla la fuente, se marca `[VERIFICAR]`; jamas se
  fabrica una referencia, un autor o un enlace plausible.
- **Solo abierto / oficial:** se admiten unicamente fuentes de acceso abierto, dominio publico o
  sitios oficiales; **prohibida la pirateria** de libros con copyright.
- **Postura en sus palabras:** para `[OFI]`, la doctrina de una tradicion se cita verbatim de su
  sitio oficial; no se le atribuye una postura que no diga su propia fuente (apoya control de M7).
- **Procedencia separada:** T4 web/oficial nunca se funde con el corpus del operador ni se presenta
  como `[TXT]`/`[LEX]` (Regla 4); toda `[INT]` apoyada en T4 debe citar el tag T4.
- **Fecha de acceso obligatoria:** toda cita T4 lleva fecha de acceso, reconociendo que el contenido
  web puede cambiar.

## Criterios de aceptacion (checkables)
- [ ] Cada cita `[WEB]`/`[OFI]` registrada tiene **URL completa + fecha de acceso (AAAA-MM-DD)** y tier **T4**.
- [ ] Cada cita `[WEB]`/`[OFI]` proviene de una pagina **efectivamente fetcheada**; conteo de citas sin fetch real == 0.
- [ ] El contenido citado (postura o texto) aparece **verbatim** en la URL declarada; conteo de citas no localizables en su URL == 0.
- [ ] Toda fuente es de **acceso abierto / dominio publico / sitio oficial**; conteo de fuentes con copyright pirateadas == 0.
- [ ] En lecturas paralelas por tradicion, cada postura `[OFI]` sale del **sitio oficial** de esa tradicion y esta en sus propias palabras; conteo de posturas atribuidas sin fuente oficial == 0.
- [ ] Donde no se hallo fuente valida, quedo **`[VERIFICAR]`** (o registro en `negative_space`); conteo de vacios rellenados con conocimiento general == 0.
- [ ] Ninguna cita `[WEB]`/`[OFI]` aparece fundida con el corpus del operador ni presentada como `[TXT]`/`[LEX]`; toda `[INT]` apoyada en T4 referencia su tag T4.
- [ ] Conteo de URLs o citas inventadas (no resolubles / no verificables) == 0.
