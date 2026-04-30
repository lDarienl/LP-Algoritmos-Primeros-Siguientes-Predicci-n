"""Definición textual de las dos gramáticas del enunciado."""

from .grammar import Grammar

# Ejercicio 1: recursión por la izquierda en S y A; el algoritmo calcula conjuntos igualmente.
GRAMMAR_EJ1_TEXT = """
S -> A uno B C | S dos
A -> B C D | A tres | epsilon
B -> D cuatro C tres | epsilon
C -> cinco D B | epsilon
D -> seis
"""

# Ejercicio 2 (se ignora cualquier línea basura tipo URL del enunciado).
GRAMMAR_EJ2_TEXT = """
S -> A B uno
A -> dos B | epsilon
B -> C D | tres | epsilon
C -> cuatro A B | cinco
D -> seis | epsilon
"""


def grammar_ejercicio_1() -> Grammar:
    return Grammar.from_lines(GRAMMAR_EJ1_TEXT.strip().splitlines(), start="S")


def grammar_ejercicio_2() -> Grammar:
    return Grammar.from_lines(GRAMMAR_EJ2_TEXT.strip().splitlines(), start="S")
