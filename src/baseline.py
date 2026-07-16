"""
Implementação da política Baseline.

A política Baseline representa uma estratégia fixa, utilizada
como referência para comparação com o algoritmo Thompson Sampling.

Neste projeto, o Baseline sempre recomenda a mesma oferta.
"""

from src.config import BASELINE_ARM


def choose_offer() -> int:
    """
    Seleciona a oferta definida como Baseline.

    Returns
    -------
    int
        Índice (arm) da oferta escolhida.
    """

    return BASELINE_ARM