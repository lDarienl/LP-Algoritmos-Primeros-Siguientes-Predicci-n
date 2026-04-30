#!/usr/bin/env python3
"""
Punto de entrada: calcula FIRST, FOLLOW y PRED para las gramáticas 1 y 2.

Uso:
  python main.py
  python main.py --ej 1
  python main.py --ej 2
"""

from __future__ import annotations

import argparse
import sys


def _ensure_utf8_stdout() -> None:
    try:
        if hasattr(sys.stdout, "reconfigure"):
            sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass


from src.algorithms import analyze_grammar
from src.grammars_data import grammar_ejercicio_1, grammar_ejercicio_2


def main() -> None:
    _ensure_utf8_stdout()
    parser = argparse.ArgumentParser(description="FIRST, FOLLOW y PRED (ASD)")
    parser.add_argument(
        "--ej",
        type=int,
        choices=(1, 2),
        default=None,
        help="Solo un ejercicio (1 o 2). Si se omite, se muestran ambos.",
    )
    args = parser.parse_args()

    jobs = []
    if args.ej is None or args.ej == 1:
        jobs.append(("Ejercicio 1 (gramática con recursión izquierda en S y A)", grammar_ejercicio_1()))
    if args.ej is None or args.ej == 2:
        jobs.append(("Ejercicio 2", grammar_ejercicio_2()))

    for title, g in jobs:
        _, _, _, report = analyze_grammar(g)
        print(title)
        print(report)


if __name__ == "__main__":
    main()
