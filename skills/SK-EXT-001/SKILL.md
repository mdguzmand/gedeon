# SK-EXT-001 — extraccion-verbatim-del-texto-original

> **Categoria:** extraccion · **La ejecuta:** GED-ING-01, GED-SIN-03 · **Fase/Gate:** F1, F3

## Proposito
Obtener el texto original (orig. + versiones provistas) por *slice* directo desde el corpus
verificable, nunca por transcripcion manual ni por reconstruccion de memoria. Una sola via de
extraccion elimina la fuente principal de fabricacion textual (M5) y garantiza que cada fragmento
quede anclado a su referencia [TXT] desde el primer momento.

## Cuando se invoca
- **F1 (Ingesta & Delimitacion):** al fijar la pericopa, GED-ING-01 extrae el texto de los versiculos
  delimitados para que el alcance propuesto en HC1 cite el texto real, no un parafraseo.
- **F3 (Exegesis):** GED-SIN-03 (y los demas lentes, cuando requieran el original) extrae el *slice*
  exacto sobre el que se hace el analisis sintactico/gramatical.
- Pertenece al DATO COMPROBABLE: todo lo extraido se sella tras HC2 (Regla 6) y no se altera.

## Entradas -> Salidas
- **Entradas:**
  - Corpus textual provisto por el operador (texto original y versiones), ya ingerido como SSOT de
    referencia con procedencia y tiering (T1).
  - Referencia de pasaje: libro, capitulo, versiculo(s) y, si aplica, version/edicion solicitada.
- **Salidas:**
  - Fragmento(s) textual(es) (palabra por palabra) del texto, copiados sin modificacion desde la fuente.
  - Tag de procedencia `[TXT:<ref>]` adjunto a cada fragmento (p. ej. formato `[TXT:Rom8.28_GK]`).
  - Registro minimo de procedencia: fuente, version/edicion y rango de versiculos extraidos.

## Procedimiento
1. **Resolver la referencia.** Normalizar libro/capitulo/versiculo y la version pedida a la clave
   de la fuente en el SSOT de referencia.
2. **Localizar la fuente en el corpus.** Confirmar que el pasaje y la version existen en el corpus
   provisto. Si no existen -> marcar `[VERIFICAR]` y detener: NO transcribir de memoria (Reglas 1 y 2).
3. **Extraer por slice.** Copiar el fragmento exacto desde la fuente, sin reescribir, sin corregir
   ortografia/acentos del original, sin "normalizar" puntuacion ni completar palabras.
4. **Adjuntar procedencia.** Anexar el tag `[TXT:<ref>]` y registrar fuente + version + rango.
5. **No mezclar capas.** No agregar morfologia, lexico, comentario ni interpretacion en este paso;
   eso corresponde a [MOR]/[LEX]/[COM]/[INT] en sus propias skills/lentes (Regla 4).
6. **Entregar al lente correspondiente** (delimitacion en F1, analisis en F3) el fragmento ya tagueado.

## Guards / antifabricacion
- **Cubre M5 (datos/citas fabricados):** prohibe inventar o reconstruir texto; la unica via legitima
  es el *slice* desde el corpus. Texto no hallado -> `[VERIFICAR]`, nunca relleno.
- **Exige `[TXT]`:** toda extraccion conserva su referencia de procedencia; un fragmento sin `[TXT]`
  se considera no verificado.
- **Refuerza Regla 4 (separacion de procedencia):** el output es solo texto; no contamina con
  morfologia, opinion de comentario ni doctrina.
- **Soporta Regla 6 (sellado):** lo extraido alimenta los datos comprobables que se sellan tras HC2.
- Sin alteracion del original: copiar tal cual previene introducir variantes espurias.

## Criterios de aceptacion (checkables)
- [ ] Cada fragmento extraido proviene por *slice* del corpus provisto (cero transcripcion manual).
- [ ] Cada fragmento lleva un tag `[TXT:<ref>]` valido y resoluble a una fuente del SSOT.
- [ ] La fuente y version/edicion de cada fragmento estan registradas (procedencia completa).
- [ ] El texto extraido coincide caracter por caracter con la fuente (sin ediciones ni normalizaciones).
- [ ] Ninguna referencia inexistente se transcribio; toda ausencia quedo marcada `[VERIFICAR]` y detuvo el paso.
- [ ] El output no contiene morfologia, lexico, comentario ni interpretacion mezclados con el texto.
