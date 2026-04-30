from __future__ import annotations

from .grammar import Grammar, Production
from .symbols import END_MARKER, EPSILON, is_nonterminal


def first_of_sequence(
    grammar: Grammar,
    first: dict[str, set[str]],
    sequence: tuple[str, ...],
) -> set[str]:
    """
    PRIMEROS(α) para una cadena de símbolos α (notas: terminales al inicio;
    si α =>* ε, entonces ε ∈ PRIMEROS(α)).
    """
    if not sequence:
        return {EPSILON}
    result: set[str] = set()
    for sym in sequence:
        if not is_nonterminal(sym):
            result.add(sym)
            return result
        fs = first[sym]
        result |= fs - {EPSILON}
        if EPSILON not in fs:
            return result
    result.add(EPSILON)
    return result


def compute_first(grammar: Grammar) -> dict[str, set[str]]:
    """
    Conjuntos FIRST para todos los no terminales (punto fijo).
    Incluye ε cuando el no terminal deriva la cadena vacía.
    """
    first: dict[str, set[str]] = {nt: set() for nt in grammar.nonterminals}
    for t in grammar.terminals:
        first[t] = {t}
    first[EPSILON] = {EPSILON}

    changed = True
    while changed:
        changed = False
        for p in grammar.productions:
            rhs_first = first_of_sequence(grammar, first, p.rhs)
            before = len(first[p.lhs])
            first[p.lhs] |= rhs_first
            if len(first[p.lhs]) > before:
                changed = True
    return first


def compute_follow(grammar: Grammar, first: dict[str, set[str]]) -> dict[str, set[str]]:
    """
    SIGUIENTES(A): terminales que pueden aparecer inmediatamente a la derecha de A.
    Se añade $ al axioma (fin de entrada).
    """
    follow: dict[str, set[str]] = {nt: set() for nt in grammar.nonterminals}
    follow[grammar.start].add(END_MARKER)

    changed = True
    while changed:
        changed = False
        for p in grammar.productions:
            rhs = p.rhs
            for i, sym in enumerate(rhs):
                if not is_nonterminal(sym):
                    continue
                beta = rhs[i + 1 :]
                fb = first_of_sequence(grammar, first, beta)
                before = len(follow[sym])
                follow[sym] |= fb - {EPSILON}
                if EPSILON in fb or not beta:
                    follow[sym] |= follow[p.lhs]
                if len(follow[sym]) > before:
                    changed = True
    return follow


def compute_pred(
    grammar: Grammar,
    first: dict[str, set[str]],
    follow: dict[str, set[str]],
) -> list[tuple[Production, set[str]]]:
    """
    PRED(A -> α):
    - Si ε ∉ PRIMEROS(α): PRED = PRIMEROS(α)
    - Si ε ∈ PRIMEROS(α): PRED = (PRIMEROS(α) - {ε}) ∪ SIGUIENTES(A)
    """
    out: list[tuple[Production, set[str]]] = []
    for p in grammar.productions:
        fa = first_of_sequence(grammar, first, p.rhs)
        if EPSILON not in fa:
            pred = set(fa)
        else:
            pred = (fa - {EPSILON}) | follow[p.lhs]
        out.append((p, pred))
    return out


def format_sets_table(
    title: str,
    first: dict[str, set[str]],
    follow: dict[str, set[str]],
    pred: list[tuple[Production, set[str]]],
    grammar: Grammar,
) -> str:
    lines = [title, "=" * len(title), ""]

    def fmt(s: set[str]) -> str:
        ordered = sorted(s - {EPSILON}) + ([EPSILON] if EPSILON in s else [])
        return "{" + ", ".join(ordered) + "}"

    lines.append("PRIMEROS (no terminales)")
    lines.append("-" * 40)
    for nt in sorted(grammar.nonterminals):
        lines.append(f"  PRIMEROS({nt}) = {fmt(first[nt])}")
    lines.append("")

    lines.append("SIGUIENTES")
    lines.append("-" * 40)
    for nt in sorted(grammar.nonterminals):
        lines.append(f"  SIGUIENTES({nt}) = {fmt(follow[nt])}")
    lines.append("")

    lines.append("PREDICCIÓN (por producción)")
    lines.append("-" * 40)
    for p, s in pred:
        lines.append(f"  PRED({p}) = {fmt(s)}")
    lines.append("")
    return "\n".join(lines)


def analyze_grammar(grammar: Grammar) -> tuple[dict[str, set[str]], dict[str, set[str]], list[tuple[Production, set[str]]], str]:
    first = compute_first(grammar)
    follow = compute_follow(grammar, first)
    pred = compute_pred(grammar, first, follow)
    report = format_sets_table(
        f"Gramática (axioma {grammar.start})",
        first,
        follow,
        pred,
        grammar,
    )
    return first, follow, pred, report
