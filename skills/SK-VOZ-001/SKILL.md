# SK-VOZ-001 — coherencia-y-voz

> **Categoria:** voz · **La ejecuta:** GED-COH-14 · **Fase/Gate:** F7 (Ensamble & Verificacion)

## Proposito
Garantizar dos cosas sobre el documento ya ensamblado (clase/informe/sermon): (1) **coherencia interna** —
sin contradicciones entre secciones, terminologia uniforme, cada afirmacion interpretativa sigue apuntando a
su dato comprobable; y (2) **voz/registro** — limpieza anti-IA (eliminar formulas robotizadas, relleno, hedging
vacio) y, en el pipeline sermon, aplicar la voz de predicador. Esta skill **nunca** altera el dato
comprobable sellado en HC2 (texto, morfologia, lexico, refs, citas textuales (palabra por palabra)); solo opera sobre la
redaccion de la capa de interpretacion.

## Cuando se invoca
En **F7**, despues del ensamblador (GED-ASM-12) y en coordinacion con el verificador de integridad
(GED-VER-13 / SK-VFY-001). El ajuste de voz se aplica **antes** de HC5 (entregable) y **despues** de que el
dato comprobable esta sellado (post-HC2). Si SK-VFY-001 detuvo el pipeline por un fallo M1–M9, esta skill NO corre
hasta que el redactor correspondiente resuelva el hallazgo.

## Entradas -> Salidas
- Entradas:
  - Documento ensamblado por GED-ASM-12 (con tags de procedencia aun presentes en working doc).
  - Nucleo exegetico sellado (HC2) como referencia de invariancia del dato comprobable.
  - Pipeline activo (class | report | sermon) para fijar el registro objetivo.
  - (Opcional) Muestras de predicacion del operador para calibrar la voz — ver STUB comentado.
- Salidas:
  - Documento con coherencia verificada y voz aplicada (working doc, tags intactos).
  - Reporte de cambios de redaccion (que se reescribio y por que), sin tocar ningun dato comprobable.
  - Lista de inconsistencias detectadas y resueltas (o marcadas para el redactor si no son de redaccion).

## Procedimiento
1. **Cargar invariantes.** Extraer del nucleo sellado (HC2) la lista de datos comprobables (numeros Strong,
   lemas, morfologia, refs, citas textuales). Estos quedan como conjunto INTOCABLE para el resto del paso.
2. **Barrido de coherencia.** Recorrer el documento de inicio a fin: detectar contradicciones entre
   secciones, terminologia divergente (mismo concepto, distintos nombres), saltos logicos, y afirmaciones
   `[INT:...]` que perdieron su puntero al dato comprobable durante el ensamble.
3. **Clasificar cada hallazgo.** Si es de **redaccion** (estilo, orden, terminologia) -> lo corrige esta
   skill. Si es de **contenido/dato comprobable** (un dato no cuadra, una cita cambio) -> NO se toca; se devuelve a
   GED-VER-13 / al redactor responsable.
4. **Limpieza anti-IA.** Eliminar formulas robotizadas, transiciones de relleno, hedging vacio, listas
   genericas y muletillas de modelo. Reescribir manteniendo el mismo significado y los mismos punteros de
   procedencia.
5. **Aplicar registro por pipeline.**
   - class: tono didactico, claridad progresiva.
   - report: registro academico/forense, sobrio.
   - sermon: voz de predicador (cadencia, apelacion, ilustraciones marcadas como tales). Si hay muestras del
     operador calibradas (STUB), ajustar a ellas.
6. **Verificacion de invariancia.** Comparar el conjunto INTOCABLE del paso 1 contra el documento reescrito:
   ningun dato comprobable puede haber cambiado, desaparecido ni mutado de cita.
7. **Emitir reporte** de cambios de voz/coherencia y entregar el working doc a HC5.

<!--
=== STUB DE CALIBRACION DE VOZ (PENDIENTE INPUT DEL OPERADOR) ===
Pegar aqui 1+ muestras de predicaciones del operador para calibrar la voz de predicador (pipeline sermon).
Reglas de la calibracion:
  - La voz se infiere de cadencia, lexico, longitud de frase y estilo de apelacion de las muestras.
  - La calibracion ajusta SOLO la capa de interpretacion (redaccion homiletica/aplicacion).
  - La calibracion NUNCA altera datos comprobables (texto, morfologia, lexico, refs, citas textuales).
  - Sin muestras: aplicar registro de predicador por defecto y marcar voz como [VERIFICAR-VOZ].

muestra_1: ""   # <- pendiente
muestra_2: ""   # <- pendiente
notas_de_estilo: ""   # rasgos explicitos que el operador quiera forzar/evitar
=== FIN STUB ===
-->

## Guards / antifabricacion
- **No inventa nada:** esta skill solo reescribe redaccion existente; no agrega contenido teologico ni datos
  lexicos (Reglas Inquebrantables 1, 2).
- **Datos comprobables intocables:** prohibe alterar texto/morfologia/lexico/refs/citas textuales sellados en HC2
  (Regla 6). El paso 6 lo verifica de forma binaria.
- **Procedencia preservada:** exige que cada `[INT:...]` conserve su puntero a `[TXT]/[MOR]/[LEX]/[XREF]/
  [COM]/[DOC]` (Reglas 3, 4).
- **Cobertura de modos de fallo:** previene/detecta la **reintroduccion** de **M5** (datos/citas fabricados)
  al verificar invariancia del dato comprobable, y vigila que la limpieza anti-IA no genere **M8** (sobre-aplicacion)
  ni borre las marcas de reflexion neumatologica/pastoral (Regla 9). Los demas modos (M1–M4, M6, M7, M9) son
  competencia de SK-VFY-001 (GED-VER-13); si esta skill los detecta, los deriva, no los corrige.
- La calibracion de voz (STUB) opera fuera del dato comprobable; jamas lo modifica.

## Criterios de aceptacion (checkables)
- [ ] **Invariancia de datos comprobables:** el conjunto de datos comprobables (Strong, lemas, morfologia, refs, citas
      textuales) es identico antes y despues; 0 alteraciones.
- [ ] **Procedencia intacta:** 100% de las afirmaciones `[INT:...]` conservan un puntero valido a un tag de
      dato comprobable/doctrina.
- [ ] **Coherencia:** 0 contradicciones internas sin resolver; terminologia uniforme para cada concepto.
- [ ] **Anti-IA:** 0 formulas robotizadas/relleno/hedging vacio remanentes segun el barrido del paso 4.
- [ ] **Registro correcto:** el documento cumple el registro del pipeline activo (class | report | sermon).
- [ ] **Voz (sermon):** si hay muestras del operador, la voz esta calibrada; si no, marcada como
      [VERIFICAR-VOZ] y aplicado el registro por defecto.
- [ ] **Derivacion limpia:** todo hallazgo de contenido/dato comprobable fue devuelto a GED-VER-13/redactor, no
      corregido por esta skill.
- [ ] **Reporte emitido:** existe el reporte de cambios de voz/coherencia con su justificacion.
