"""
Simulador do ambiente de recomendação.

Cada oferta possui uma probabilidade de sucesso previamente
definida em config.py. O simulador retorna uma recompensa
binária (0 ou 1), representando a resposta do cliente à
oferta apresentada.
"""

import numpy as np

from src.config import ARM_SUCCESS_PROBABILITIES


def simulate_reward(arm: int) -> int:
    """
    Simula a recompensa obtida por uma oferta.

    Parameters
    ----------
    arm : int
        Índice da oferta selecionada.

    Returns
    -------
    int
        Reward binária:
        1 -> cliente aceitou a oferta.
        0 -> cliente recusou a oferta.
    """

    if arm not in ARM_SUCCESS_PROBABILITIES:
        raise ValueError(f"Oferta inválida: {arm}")

    probability = ARM_SUCCESS_PROBABILITIES[arm]

    reward = np.random.binomial(1, probability)

    return int(reward)