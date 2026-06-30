# SK-DID-001 — estructura-didactica

> **Categoria:** didactica · **La ejecuta:** GED-ASM-12, GED-PAS-10 · **Fase/Gate:** F6 (pipeline class)

## Proposito
Convertir el nucleo exegetico SELLADO (post-HC2) en los componentes del modo clase:
objetivos de aprendizaje, progresion didactica, preguntas de discusion y hand-out. Garantiza
que cada elemento didactico TRACE al dato comprobable y no introduzca contenido sin cita.

## Cuando se invoca
En F6 (empaque por pipeline), exclusivamente cuando el pipeline activo es **data-to-class**.
Corre DESPUES de F4 (nucleo & sellado, [HC2] aprobado) y de F5 (reflexion teologica). Su salida
alimenta la estructura presentada en HC3 y el ensamble de F7.

## Entradas -> Salidas
- Entradas:
  - Nucleo exegetico sellado (datos comprobables + sintesis de "significado") de GED-SYN-07.
  - Aplicacion/reflexion pastoral de GED-PAS-10 (F6) marcada como reflexion teologica.
  - Outline de clase propuesto/aprobado en HC3 (si ya existe).
- Salidas:
  - Lista de objetivos de aprendizaje (cada uno con cita de dato comprobable).
  - Progresion didactica (secuencia significado -> significancia).
  - Preguntas de discusion ancladas al texto/nucleo.
  - Hand-out (resumen para el estudiante) con aparato de procedencia en working doc.

## Procedimiento
1. Cargar el nucleo sellado; listar las afirmaciones de significado disponibles con su tag de dato comprobable.
2. Derivar objetivos de aprendizaje: cada objetivo se redacta como resultado verificable y cita
   al menos un tag de dato comprobable ([TXT]/[MOR]/[LEX]/[XREF]/[COM]) o el nodo del nucleo del que proviene.
3. Ordenar la progresion: primero significado (exegesis), luego significancia (aplicacion); nunca al reves.
4. Formular preguntas de discusion ligadas a un objetivo y a su dato comprobable; separar preguntas de
   observacion (sobre el texto) de preguntas de aplicacion (marcadas como tales).
5. Redactar el hand-out a partir SOLO de objetivos y nucleo ya citados; no agregar datos nuevos.
6. Marcar todo elemento aplicativo/pastoral como reflexion (no como dato exegetico); las aplicaciones siguen los **dos ejes** de GED-PAS-10 —VERTICAL (relacion con Dios) y HORIZONTAL (vida cotidiana)— y su **intencion autorial** hacia los destinatarios, sin forzar donde el texto no la da.
7. Etiquetar cada afirmacion interpretativa con [INT:...] apuntando a su dato comprobable en el working doc.

## Guards / antifabricacion
- Prohibe introducir pasajes, lemas, numeros de Strong, morfologia o citas de comentario que no
  esten ya en el nucleo sellado (cubre M5 datos/citas fabricados).
- Exige que cada objetivo y cada pregunta cite dato comprobable ([TXT]/[MOR]/[LEX]/[XREF]/[COM]) o nodo del
  nucleo; toda interpretacion lleva [INT:...] apuntando a uno de esos (Regla 3).
- Mantiene el orden significado->significancia y bloquea saltar a aplicacion sin significado establecido
  (cubre M8 sobre-aplicacion; refuerza Regla 5).
- No re-abre los datos sellados (solo lectura): si hace falta cambiar un dato, DETIENE y vuelve a HC2 (Regla 6).
- Separa observacion del texto de aplicacion pastoral; lo pastoral va marcado como reflexion (Regla 9),
  evitando presentar aplicacion como sentido llano (cubre M7 conflacion doctrinal de refilon).
- No descontextualiza versiculos al armar objetivos/preguntas (cubre M2 prooftexting).

## Criterios de aceptacion (checkables)
- [ ] Existen >= 1 objetivos de aprendizaje y cada uno cita >= 1 tag de dato comprobable o nodo del nucleo.
- [ ] Ningun objetivo, pregunta o linea del hand-out introduce pasaje, lema, Strong, morfologia o
      cita de comentario ausente en el nucleo sellado.
- [ ] La progresion ubica todo elemento de significado ANTES de cualquier elemento de aplicacion.
- [ ] Toda afirmacion interpretativa lleva tag [INT:...] que apunta a un dato comprobable existente.
- [ ] Las preguntas estan clasificadas (observacion vs. aplicacion) y las de aplicacion van marcadas como reflexion.
- [ ] Cero modificaciones a los datos sellados (solo lectura); cualquier necesidad de cambio queda registrada como retorno a HC2.
