from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable

from .symbols import EPSILON, is_nonterminal


@dataclass(frozen=True)
class Production:
    """Regla A -> α como secuencia de símbolos (α puede ser vacía = ε)."""

    lhs: str
    rhs: tuple[str, ...]

    def __str__(self) -> str:
        if not self.rhs:
            return f"{self.lhs} -> {EPSILON}"
        return f"{self.lhs} -> {' '.join(self.rhs)}"


@dataclass
class Grammar:
    productions: list[Production]
    start: str

    def __post_init__(self) -> None:
        nts: set[str] = set()
        self.terminals: set[str] = set()
        for p in self.productions:
            nts.add(p.lhs)
            for s in p.rhs:
                if is_nonterminal(s):
                    nts.add(s)
                elif s != EPSILON:
                    self.terminals.add(s)
        self.nonterminals = nts

    def productions_for(self, lhs: str) -> list[Production]:
        return [p for p in self.productions if p.lhs == lhs]

    @staticmethod
    def from_lines(lines: Iterable[str], start: str) -> Grammar:
        """
        Formato por línea: "LHS -> RHS"
        RHS: símbolos separados por espacio; alternativas con | en la misma línea
             o líneas distintas con el mismo LHS.
        ε: palabra vacía como token "epsilon" o línea "A ->" (vacío).
        """
        prods: list[Production] = []
        for raw in lines:
            line = raw.strip()
            if not line or line.startswith("#"):
                continue
            if "->" not in line:
                continue
            head, rest = line.split("->", 1)
            lhs = head.strip()
            alternatives = [a.strip() for a in rest.split("|")]
            for alt in alternatives:
                tokens = alt.split()
                if not tokens or (len(tokens) == 1 and tokens[0].lower() == "epsilon"):
                    rhs: tuple[str, ...] = ()
                else:
                    rhs = tuple(tokens)
                prods.append(Production(lhs, rhs))
        return Grammar(prods, start)
