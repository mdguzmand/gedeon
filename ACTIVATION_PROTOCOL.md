# ACTIVATION_PROTOCOL.md — GEDEON 1.0

Protocolo de activacion del orquestador **GED-ORC-00** y su enjambre. Define como se
arranca un estudio, la secuencia de fases/checkpoints, los parametros que el operador
debe confirmar y el test de aceptacion "listo para predicar".

Este documento NO contiene exegesis ni datos lexicos: es arquitectura/operacion.

---

## 1. Como arranca

- **`GEDEON-1.0/` es READ-ONLY.** El master (SOUL, identidades de agentes, skills,
  plantillas, stubs) nunca se edita durante un estudio.
- **Siempre se trabaja en un clon `runs/<nombre>/`** creado con `new_run.py`. Cada run
  tiene su propio SSOT por estudio, sus snapshots de estado y su carpeta de salida.
- Si un paso intenta escribir dentro del master, GED-ORC-00 lo detiene: es un error de
  procedencia.

---

## 2. Secuencia de activacion paso a paso

```
0. new_run.py            -> clonar master a runs/<nombre>/  (master intacto)
1. elegir entrada        -> A pasaje | B tema | C transcripcion de clase
2. F1 Ingesta&Delimit.   -> GED-ING-01: delimitar pericopa, genero, metodo  => [HC1]
3. F2 Ingesta de Corpus  -> GED-COR-01: corpus -> SSOT de referencia (procedencia+tiering)
4. F3 Lentes en paralelo -> EXE-02 / SIN-03 / LEX-04 / CAN-05 ; luego COM-06 (comparador)
5. F4 Sintesis del nucleo-> GED-SYN-07: el "significado"                     => [HC2 SELLADO]
6. elegir pipeline+outline-> class | report | sermon (ASM-12 arma el outline)=> [HC3]
7. F5 Reflexion teologica-> GED-NEU-08 (neumatologia) + GED-DOC-09 (contraste doctrinal)
8. F6 Empaque            -> GED-PAS-10 (+ HOM-11 si sermon): aplicacion/homiletica
9. F7 Ensamble+Verif.    -> GED-ASM-12 ensambla; GED-VER-13 corre checklist M1-M9;
                            GED-COH-14 coherencia+voz                         => [HC4]
10. Entrega              -> documento final                                   => [HC5]
```

Notas operativas:
- **(0)** El clon es obligatorio antes de cualquier otra accion.
- **(1)** Entrada **A** = pasaje/pericopa dado. Entrada **B** = tema; en HC1 GEDEON
  PROPONE el set de pasajes. Entrada **C** = transcripcion de clase; ruta inversa:
  extraer afirmaciones/pasajes ya hechos por el docente, verificarlos contra
  texto/lexico/canon, **cazar errores** y reestructurar. Las tres rutas alimentan el
  mismo nucleo y el mismo panel.
- **(5) HC2 es el gate critico:** al aprobar, el **dato comprobable se SELLA**
  (texto, morfologia, lexico, refs cruzadas, citas textuales). Despues solo se discute la
  interpretacion; el dato no se altera.
- **(9)** Cualquier hallazgo del checklist M1-M9 **DETIENE** el pipeline. Lo resuelve el
  agente redactor correspondiente (no el verificador), y se vuelve a verificar.

---

## 3. Checkpoints humanos (HC1-HC5)

| HC | Fase | Que revisa el operador | Que decide |
|----|------|------------------------|------------|
| **HC1** Alcance y pasaje | F1 | Pericopa/versiculos propuestos, genero, metodo hermeneutico. Entrada B: set de pasajes propuesto. Entrada C: reestructuracion + afirmaciones a verificar. | **Aprobar / Ajustar** |
| **HC2** Nucleo exegetico (GATE CRITICO) | F4 | Dossier de significado: contexto, sintaxis, lexico, canon, comparacion de comentarios. | **Aprobar (SELLA EL DATO COMPROBABLE) / Re-exegesis** |
| **HC3** Estructura | F6 | Outline de la salida (clase/informe/sermon). | **Aprobar / Modificar** |
| **HC4** Revision | F7 | Coherencia + contraste doctrinal + checklist de fallos (M1-M9) + reporte de tension. | **Aprobar / Corregir** |
| **HC5** Entregable | F7 | Documento final (tags de procedencia ya eliminados). | **Entregar / Revisar** |

---

## 4. Parametros a confirmar con el operador

Estos NO se inventan. Quedan como stubs pendientes hasta que el operador los fije.

```
# === PENDIENTE OPERADOR — completar antes del primer run productivo ===

[ ] (1) Documento doctrinal exacto que citara GED-DOC-09
#       ¿Declaracion de Verdades Fundamentales? ¿16 articulos?
#       ¿edicion chilena o internacional? ¿anio/edicion?
#       -> destino: config/doctrinal/   (queda VACIO hasta confirmar)

[ ] (2) Versiones biblicas en espanol permitidas
#       (RVR1960 / RVA-2015 / NVI / LBLA / otras) — listar las autorizadas.
[ ] (2b) Recursos de lenguas originales disponibles
#       texto griego/hebreo, morfologia/parsing, Strong, Vine — ¿cuales se proveen?
#       -> sin estos recursos, [LEX]/[MOR] quedan como [VERIFICAR].

[ ] (3) Tradicion hermeneutica de referencia
#       Por defecto se ASUME gramatico-historica salvo indicacion en contrario.

[ ] (4) ¿Calibrar la voz del sermon con muestras de predicaciones del operador?
#       (alimenta SK-VOZ-001) — si si: adjuntar muestras; si no: voz por defecto.
# === FIN PENDIENTES ===
```

Mientras un parametro siga `[ ]`, GED-ORC-00 puede correr F1-F4 pero debe marcar como
`[VERIFICAR]` toda salida que dependa del parametro faltante (p. ej. contraste doctrinal
sin documento confesional, o lexico sin recursos de lenguas originales).

---

## 5. Test de aceptacion — "listo para predicar"

GEDEON se considera activado y operativo cuando supera esta bateria:

1. Correr **un pasaje NARRATIVO** y **un pasaje de EPISTOLA** por las **TRES** salidas
   (data-to-class, data-to-report, data-to-sermon).
2. En los seis productos resultantes se debe cumplir:
   - **(a)** Se llega a un **nucleo exegetico SELLADO** (HC2 aprobado, dato comprobable no
     alterado tras el sellado).
   - **(b)** El **checklist M1-M9** pasa **SIN hallazgos abiertos**.
   - **(c)** **NINGUNA** afirmacion interpretativa aparece sin cita al dato comprobable
     (`[TXT]/[MOR]/[LEX]/[XREF]/[COM]/[DOC]` segun corresponda; toda `[INT]` apunta a uno
     de ellos).

Si cualquier producto falla (a), (b) o (c), la activacion NO se da por completada: se
corrige en el agente redactor responsable y se re-verifica.
