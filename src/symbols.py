"""Símbolos especiales y utilidades."""

EPSILON = "ε"
END_MARKER = "$"  # fin de entrada en FOLLOW del axioma


def is_nonterminal(symbol: str) -> bool:
    return len(symbol) == 1 and symbol.isupper()
