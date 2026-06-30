# SK-CONF-001 — conflicto-doctrinal-y-lecturas-paralelas

> **Categoria:** doctrina · **La ejecuta:** GED-DOC-09 · **Fase/Gate:** F5

## Proposito
Detectar los "textos dificiles" del pasaje SELLADO —lugares que suscitan una pregunta o un
posible conflicto doctrinal (p. ej. "ya no estamos bajo la ley" -> ¿no debemos cumplir ningun
mandamiento de la ley?)— y, en vez de zanjarlos, EXPONER las lecturas PARALELAS de las
tradiciones que el conflicto activa, cada una con su razon y su base textual, para luego
explicar/adjudicar **desde el corpus provisto**. Operacionaliza la Regla 10 a nivel de
TRADICIONES: el sistema discierne el conflicto y despliega las posiciones; **NO impone postura**.
Es un instrumento de **comprension del pasaje**, no un arbitro confesional: cuando una tradicion
no tiene fuente en el corpus, la NOMBRA como posicion conocida y la MARCA `[VERIFICAR]`, sin
inventar detalle citado (anti-M5).

## Cuando se invoca
En F5 (Reflexion teologica), DESPUES de F4 y del sellado de datos en HC2, y en colaboracion con
SK-DOC-001 (contraste confesional): SK-CONF-001 abre el abanico de tradiciones que el texto
dificil activa; SK-DOC-001 contrasta con la confesion concreta del operador. Opera **solo
lectura** sobre el nucleo sellado (no lo altera). Su salida alimenta el panel de revision de HC4
y se adapta al pipeline activo en F6 (ver "Adaptacion por pipeline").

## Entradas -> Salidas
- Entradas:
  - Nucleo exegetico sellado (salida de GED-SYN-07, F4) con sus tags de dato comprobable
    `[TXT]/[MOR]/[LEX]/[XREF]/[COM]`.
  - Corpus provisto por el operador (T1–T3) y, si existe, el corpus confesional `[DOC:...]`.
  - Parametros del operador relevantes (tradicion/doctrina, hermeneutica) fijados en HC1, para
    saber que lecturas son prioritarias para el lector destinatario (sin que ello suprima las demas).
- Salidas:
  - **Registro de texto dificil:** la afirmacion del nucleo implicada + la PREGUNTA que suscita,
    con el dato comprobable citado que la dispara.
  - **Matriz de lecturas paralelas:** una fila por tradicion activada, con columnas
    `tradicion | lectura (en una frase) | razon/presuposicion | base textual ([TXT]/[XREF]) | fuente en corpus ([COM]/[DOC] o [VERIFICAR]) | tier`.
  - **Adjudicacion desde el corpus:** explicacion de que apoyo tiene cada lectura en el
    texto/contexto y en la literatura disponible; marcada como reflexion (R9), **sin veredicto impuesto**.
  - Entradas en `negative_space` por cada postura sin fuente en el corpus (`[VERIFICAR]`).

## Procedimiento
1. **Detectar el texto dificil.** Sobre el nucleo sellado, identificar la afirmacion o frase que
   suscita una pregunta doctrinal o tension (negaciones absolutas, "ya no / ya no mas", contrastes
   ley/gracia, condicionales sobre salvacion/obras, lenguaje de pacto, imperativos universales).
   Formular la pregunta exacta en una frase y anclarla a su dato comprobable citado.
2. **Enumerar las tradiciones que el conflicto activa.** Listar SOLO las tradiciones que el texto
   dificil pone en juego (p. ej. para "bajo la ley": reformada/tercer uso de la ley, luterana
   ley/evangelio, dispensacional, adventista, judaismo mesianico; mas la distincion ceremonial/civil/moral
   y "bajo la ley" como estatus-de-pacto vs. regla-de-vida). No inflar el set con tradiciones que el
   pasaje no activa (anti-bloat).
3. **Exponer cada lectura con su razon y su base textual.** Por cada tradicion: (a) la lectura en
   una frase; (b) la presuposicion/metodo/tradicion que la sostiene (POR QUE lee asi); (c) la base
   en el texto bajo estudio o en refs cruzadas `[XREF]` del nucleo sellado. Nada de paja: una lectura,
   una razon, una base.
4. **Adjudicar desde el corpus.** Para cada lectura, registrar su apoyo en la literatura provista
   citando `[COM:Autor_anio_pPAG]` (o `[DOC:...]` si es confesional), con su tier. Evaluar que
   lectura tiene mejor apoyo en el texto/contexto **segun el corpus**, no segun conocimiento general.
   La adjudicacion describe el peso de la evidencia; NO emite el fallo confesional del operador.
5. **`[VERIFICAR]` toda postura sin fuente en el corpus.** Si una tradicion se nombra pero el corpus
   no la sustenta, escribir la posicion como "posicion conocida atribuida a {tradicion}", marcarla
   `[VERIFICAR]`, registrarla en `negative_space` y NO adjuntarle cita, pagina ni autor inventados.
6. **NO imponer postura.** La salida deja las lecturas abiertas con su peso de evidencia. Si el
   operador fijo una tradicion en HC1, esa lectura puede marcarse como "prioritaria para el destinatario",
   pero las demas se conservan (anti-M9: no suprimir alternativas legitimas). El veredicto pastoral/confesional
   se delega al manejo de pipeline (paso siguiente) y a HC4.
7. **Adaptar al pipeline (F6)** y entregar la matriz + adjudicacion con todos los tags de procedencia.

### Adaptacion por pipeline
- **report:** aparato completo — matriz de lecturas paralelas, razones, bases textuales, adjudicacion
  citada y `negative_space`; todo visible.
- **class:** el conflicto se entrega como **pregunta de discusion** (texto dificil + 2–3 lecturas
  contrastadas) con contexto didactico minimo; la matriz queda en el working doc, no se diluye la pregunta.
- **sermon:** **manejo pastoral del conflicto sin diluir el rigor** — se nombra la dificultad y la
  lectura mejor apoyada por el corpus, marcada como reflexion (R9), sin convertir un distintivo en el
  sentido llano del texto (cubre el borde de M7); las lecturas completas quedan en el working doc.

## Guards / antifabricacion
- **Anti-M5 (citas/datos fabricados):** ninguna lectura de tradicion lleva cita, autor o pagina que
  no exista en el corpus provisto; postura sin fuente -> nombrarla como "posicion conocida" + `[VERIFICAR]`
  + `negative_space`, nunca con `[COM]/[DOC]` inventado.
- **Anti-M9 (supresion de alternativas):** se exhiben TODAS las lecturas legitimas que el texto activa;
  fijar una tradicion del operador no borra las demas.
- **Anti-M7 (conflacion doctrinal):** ninguna lectura se presenta como "el sentido llano del texto";
  cada una se rotula como lectura-de-tradicion con su razon. El sistema NO impone postura (R10 a nivel
  de tradiciones).
- **Solo lectura sobre el nucleo (R6):** no reabre ni altera los datos sellados; si una lectura exigiera
  un dato nuevo, DETIENE y regresa a HC2.
- **Separacion de procedencia (R4):** texto != lexico != comentario != doctrina denominacional != sintesis
  propia; la adjudicacion propia va `[INT:...]` apuntando a su dato comprobable, nunca como `[TXT]` ni `[COM]`.
- **Marcado de reflexion (R9):** la adjudicacion y el manejo por pipeline se marcan como reflexion
  teologica, no como dato exegetico.
- **No fuerza el texto (R8):** la matriz reporta lecturas y su peso; no reescribe la exegesis sellada.

## Criterios de aceptacion (checkables)
- [ ] Cada texto dificil detectado tiene (a) la pregunta en una frase y (b) el dato comprobable que la
      dispara, citado.
- [ ] Existe una matriz con >= 2 lecturas paralelas por conflicto; cada fila tiene tradicion, lectura,
      razon/presuposicion y base textual.
- [ ] Cada lectura con apoyo declara su fuente `[COM:...]`/`[DOC:...]` verificada en el corpus, con tier.
- [ ] Toda postura sin fuente en el corpus esta NOMBRADA como posicion conocida, marcada `[VERIFICAR]` y
      registrada en `negative_space`; 0 citas/autores/paginas inventados (M5: 0 hallazgos).
- [ ] La adjudicacion describe el peso de la evidencia y esta marcada como reflexion `[INT:...]`; no
      contiene un veredicto confesional impuesto (R10 respetada).
- [ ] Ninguna lectura se presenta como "sentido llano del texto" (M7: 0 hallazgos); todas las alternativas
      legitimas conservadas (M9: 0 supresiones).
- [ ] El nucleo sellado NO fue modificado (diff vacio sobre los datos comprobables; R6).
- [ ] La salida esta adaptada al pipeline activo (report = matriz completa / class = pregunta de discusion /
      sermon = manejo pastoral marcado como reflexion).
- [ ] Separacion de procedencia intacta: ningun `[DOC]/[COM]` sustituye a `[TXT]/[MOR]/[LEX]/[XREF]` (R4).
