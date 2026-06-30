# SK-HOM-001 — estructura-homiletica

> **Categoria:** homiletica · **La ejecuta:** GED-HOM-11 · **Fase/Gate:** F6 (sermon)

## Proposito
Transformar el nucleo exegetico SELLADO (post-HC2) en una estructura homiletica predicable:
una idea central (big idea) unica, un bosquejo derivado del texto, ilustraciones marcadas como
tales, aplicacion anclada al significado y un llamado/apelacion. Evita el salto de texto a
aplicacion sin significado establecido (M8) y mantiene la separacion dato comprobable/interpretacion:
la predicacion es la capa de interpretacion, nunca dato.

## Cuando se invoca
En F6 (empaque por pipeline), unica y exclusivamente en el pipeline **data-to-sermon**, despues
de que HC2 sello los datos comprobables y antes de HC3 (estructura). Opera sobre el nucleo de
GED-SYN-07 y la aplicacion pastoral de GED-PAS-10; su salida alimenta el outline que se presenta
en HC3.

## Entradas -> Salidas
- Entradas:
  - Nucleo exegetico sellado (significado del pasaje, con tags [TXT]/[MOR]/[LEX]/[XREF]/[COM]).
  - Aplicacion pastoral de GED-PAS-10 (reflexion marcada).
  - Pericopa, genero y metodo hermeneutico fijados en F1 (HC1).
  - (Opcional) Muestras de voz del operador para calibracion homiletica.
- Salidas:
  - Idea central (big idea): una sola frase, declarativa, derivada del significado sellado.
  - Bosquejo homiletico (puntos/movimientos), cada uno con su dato comprobable citado.
  - Ilustraciones, **cada una rotulada [ILUSTRACION]** (no son dato ni exegesis).
  - Aplicacion: anclada a un punto del bosquejo y al significado, no universalizando lo culturalmente especifico.
  - Llamado/apelacion final.
  - Working doc con tags de procedencia intactos (se eliminan solo en el entregable final, F7).

## Procedimiento
1. Leer el nucleo sellado y extraer el "significado" del pasaje SIN reabrir la exegesis (datos comprobables inmutables tras HC2).
2. Formular UNA idea central (big idea) que sintetice el significado; debe poder rastrearse a un dato comprobable citado [INT:...]->([TXT]/[LEX]/...).
3. Derivar el bosquejo del texto (no imponer una plantilla externa); cada punto cita su dato comprobable.
4. Para cada aplicacion, verificar que primero se establecio el significado del punto al que se ancla (anti-M8); si no, devolver el punto a significado antes de aplicar.
5. Insertar ilustraciones solo donde sirvan al punto; rotular cada una con [ILUSTRACION] y marcar si es hipotetica/anecdotica.
6. Redactar el llamado/apelacion como apelacion pastoral, marcado como reflexion teologica (no como dato exegetico, R9).
7. Calibrar voz de predicador (anti-IA) si hay muestras del operador; no alterar el contenido del dato comprobable al hacerlo.
8. Entregar el working doc con todos los tags de procedencia para el ensamble (GED-ASM-12) y la verificacion (GED-VER-13).

## Guards / antifabricacion
- **No reabre los datos sellados:** no introduce nuevos datos lexicos, morfologia, Strong, refs cruzadas ni citas de comentario (R1, R6); si falta dato comprobable para un punto -> [VERIFICAR], no inventar (M5).
- **Marcado obligatorio de ilustraciones:** toda ilustracion lleva [ILUSTRACION]; ninguna ilustracion puede presentarse como texto biblico, dato lexico o conclusion exegetica.
- **Anti M8 (sobre-aplicacion):** ninguna aplicacion sin significado previamente establecido; no universaliza lo culturalmente especifico.
- **Procedencia:** cada afirmacion homiletica relevante es [INT:...] y apunta a [TXT]/[MOR]/[LEX]/[XREF]/[COM]; el llamado se marca como reflexion (R3, R9).
- **No fuerza doctrina:** la apelacion no convierte un distintivo denominacional en el sentido llano del texto (delega contraste a GED-DOC-09; cubre el borde de M7).

## Criterios de aceptacion (checkables)
- [ ] Existe exactamente UNA idea central (big idea) declarativa.
- [ ] Cada punto del bosquejo cita al menos un tag de dato comprobable ([TXT]/[MOR]/[LEX]/[XREF]/[COM]).
- [ ] Toda ilustracion esta rotulada con [ILUSTRACION]; 0 ilustraciones sin marcar.
- [ ] Cada aplicacion se ancla a un punto cuyo significado ya quedo establecido (M8: 0 hallazgos).
- [ ] 0 datos lexicos/morfologicos/citas nuevos respecto del nucleo sellado (M5: 0 hallazgos).
- [ ] El llamado/apelacion esta marcado como reflexion teologica, no como dato.
- [ ] El working doc conserva todos los tags de procedencia (no se eliminan antes de F7).
