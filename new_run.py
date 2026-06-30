#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
new_run.py — Clonador de runs para GEDEON 1.0
=============================================

Crea un RUN nuevo clonando el master GEDEON-1.0 hacia runs/<slug>/.

Principio operativo:
  - El MASTER es READ-ONLY. Nunca se trabaja sobre el; se trabaja SIEMPRE en el clon.
  - Cada estudio (pasaje o tema) vive aislado en su propia carpeta runs/<slug>/,
    con su propio SSOT, snapshots y verificaciones.

Uso:
  python new_run.py "Romanos 8:28-30"
  python new_run.py "El temor de Jehova"

Solo stdlib (shutil, os, sys, argparse, pathlib, re).
"""

import argparse
import re
import shutil
import sys
import unicodedata
from pathlib import Path

# La raiz del master es el directorio donde vive ESTE script.
# Asi el clonador funciona sin importar desde donde se invoque.
MASTER_ROOT = Path(__file__).resolve().parent

# Subcarpeta que aloja todos los runs clonados.
RUNS_DIRNAME = "runs"

# Patrones que NUNCA se copian al clon (no contaminar el run con artefactos del master).
IGNORE_PATTERNS = shutil.ignore_patterns(
    RUNS_DIRNAME,      # no clonar runs dentro de runs (recursion)
    "corpus",          # biblioteca compartida (GBs): los runs la referencian en el master, no la copian
    ".git",            # historial de versiones del master
    "__pycache__",     # cache de bytecode de Python
    "*.pyc",           # bytecode suelto
    "*.db",            # bases de datos de memoria (cada run inicia la suya)
    ".pytest_cache",   # cache de tests
    ".mypy_cache",     # cache de type-checking
    ".cache",          # caches genericas
)


def slugify(nombre: str) -> str:
    """
    Normaliza el nombre del run a un slug seguro para carpeta.

    Reglas:
      - minusculas
      - quita acentos/diacriticos problematicos (ASCII fold)
      - ':' y espacios -> '-'
      - colapsa cualquier caracter no [a-z0-9-] en '-'
      - colapsa guiones repetidos y recorta extremos

    Ej.: "Romanos 8:28-30" -> "romanos-8-28-30"
         "El temor de Jehova" -> "el-temor-de-jehova"
    """
    # Descompone y elimina marcas diacriticas (a -> a, n con tilde -> n, etc.)
    sin_acentos = unicodedata.normalize("NFKD", nombre)
    sin_acentos = sin_acentos.encode("ascii", "ignore").decode("ascii")

    s = sin_acentos.lower().strip()
    # Cualquier secuencia que no sea letra/numero ASCII -> un solo guion.
    s = re.sub(r"[^a-z0-9]+", "-", s)
    # Recorta guiones de los extremos.
    s = s.strip("-")
    return s


def clonar_run(nombre: str) -> Path:
    """
    Clona el master hacia runs/<slug>/ y devuelve la ruta del clon.

    Falla (sin sobrescribir) si el destino ya existe.
    """
    slug = slugify(nombre)
    if not slug:
        sys.exit(
            "ERROR: el nombre del run quedo vacio tras normalizar.\n"
            f"  Entrada: {nombre!r}\n"
            "  Provee un pasaje o tema con al menos una letra o numero."
        )

    destino = MASTER_ROOT / RUNS_DIRNAME / slug

    # No sobrescribir: proteger trabajo previo.
    if destino.exists():
        sys.exit(
            f"ERROR: el run ya existe -> {destino}\n"
            "  No se sobrescribe. Usa otro nombre o elimina/renombra el run anterior\n"
            "  manualmente si de verdad quieres reemplazarlo."
        )

    # Asegura que exista runs/ (no se incluye en el copytree porque esta en IGNORE).
    (MASTER_ROOT / RUNS_DIRNAME).mkdir(parents=True, exist_ok=True)

    # Clona el arbol del master, excluyendo los patrones definidos.
    # dirs_exist_ok=False (defecto): si destino existiera, fallaria; ya lo validamos arriba.
    shutil.copytree(MASTER_ROOT, destino, ignore=IGNORE_PATTERNS)

    return destino, slug


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="new_run.py",
        description="Clona el master GEDEON-1.0 hacia runs/<slug>/ para iniciar un estudio nuevo.",
    )
    parser.add_argument(
        "nombre",
        help='Pasaje o tema del run. Ej.: "Romanos 8:28-30" o "El temor de Jehova".',
    )
    args = parser.parse_args()

    destino, slug = clonar_run(args.nombre)

    # Reporte operativo.
    print(f"Run creado: {destino}")
    print("El master es READ-ONLY; trabaja SIEMPRE en este clon.")
    print(
        "Opcional: inicializa la DB del run con:\n"
        f"  python gedeon_memory.py init --db {RUNS_DIRNAME}/{slug}/gedeon_memory_{slug}.db"
    )


if __name__ == "__main__":
    main()
