# SK-XREF-001 — referencias-cruzadas-canonicas

> **Categoria:** canon · **La ejecuta:** GED-CAN-05 · **Fase/Gate:** F3

## Proposito
Construir referencias cruzadas canonicas verificables que situen el pasaje en estudio
dentro del contexto del canon, sin inventar conexiones. Cada referencia cruzada queda
trazada con su tag [XREF] y validada contra el texto provisto, de modo que el nucleo
exegetico (F4) descanse sobre un mapa canonico real y no sobre asociaciones fabricadas.

## Cuando se invoca
En F3 (Exegesis, lentes en paralelo), como el lente de referencias cruzadas / contexto
canonico ejecutado por GED-CAN-05. Corre junto a los demas lentes (contexto, sintaxis,
lexico) y antes del comparador de comentarios y de la sintesis del nucleo. Su salida
alimenta a GED-SYN-07 y queda sujeta al sellado de los datos comprobables en HC2.

## Entradas -> Salidas
- Entradas:
  - Pericopa delimitada y genero/metodo fijados en F1 (GED-ING-01).
  - Texto biblico original + versiones provistas (datos comprobables).
  - SSOT de referencia de F2 (GED-COR-01): cadenas de referencias cruzadas, indices
    canonicos y/o aparato provistos, con su procedencia y tier.
- Salidas:
  - Lista de referencias cruzadas canonicas, cada una con tag `[XREF:origen->destino]`.
  - Para cada [XREF]: tipo de vinculo (cita directa / alusion / paralelo tematico /
    contraste / cumplimiento), nota breve del nexo, y cita textual (palabra por palabra) del texto destino.
  - Marca `[VERIFICAR]` en toda referencia no confirmable contra el corpus provisto.

## Procedimiento
1. Tomar la pericopa delimitada y enumerar los versiculos que se cruzaran.
2. Para cada candidato a referencia cruzada, recuperar el destino UNICAMENTE desde el
   texto provisto o el SSOT de referencia de F2; nunca desde memoria general.
3. Confirmar que el versiculo destino existe y dice lo citado: pegar la cita textual del
   texto destino y registrar su procedencia y tier (T1 indices/aparato vs material citado).
4. Clasificar el vinculo (cita directa / alusion / paralelo tematico / contraste /
   cumplimiento) y describir en una linea el nexo observable en ambos textos.
5. Emitir el tag `[XREF:origen->destino]` por cada referencia validada (formato del CANON).
6. Para toda referencia que no se pueda verificar contra texto/corpus provisto, marcarla
   `[VERIFICAR]` y NO incluirla como conexion afirmada en el nucleo.
7. Entregar la lista a GED-SYN-07; declarar cualquier laguna en negative_space.

## Guards / antifabricacion
- Previene referencias cruzadas inventadas: numeros de versiculo, pasajes destino o nexos
  canonicos que no existan en el texto/corpus provisto (Regla 1, Regla 2).
- Exige el tag `[XREF:origen->destino]` con cita textual del destino; toda afirmacion
  interpretativa sobre la conexion es [INT:...] que apunta a su [XREF] (Regla 3).
- Mantiene la separacion de procedencia: indice/aparato canonico != cita de comentario !=
  sintesis propia (Regla 4); declara el tier citado.
- Cubre principalmente **M5** (datos/citas fabricados: referencia cruzada fantasma o
  versiculo destino inexistente). Apoya el control de **M2** (prooftexting): el nexo debe
  respetar el contexto literario del destino, no extraerlo de su contexto.
- Cualquier hallazgo de fabricacion lo reporta GED-VER-13 (SK-VFY-001) y detiene el
  pipeline; lo resuelve el redactor del lente, no el verificador.

## Criterios de aceptacion (checkables)
- Toda referencia cruzada de la salida lleva tag `[XREF:origen->destino]` con el formato
  del CANON.
- Cada [XREF] incluye cita textual del versiculo destino y su procedencia/tier.
- Cero referencias cuyo destino no exista o no diga lo citado en el corpus provisto
  (M5 = 0 hallazgos).
- Cada [XREF] declara su tipo de vinculo y un nexo en una linea.
- Toda referencia no verificable esta marcada `[VERIFICAR]` y excluida de las conexiones
  afirmadas; las lagunas estan en negative_space.
- Ninguna afirmacion interpretativa sobre conexiones canonicas aparece sin su [XREF] de
  datos comprobables (Regla 3 satisfecha).
