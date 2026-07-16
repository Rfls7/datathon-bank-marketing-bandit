"""
Métricas utilizadas na avaliação dos algoritmos de recomendação.

Este módulo concentra as funções responsáveis por calcular as
principais métricas utilizadas na comparação entre o modelo
Baseline e o algoritmo Thompson Sampling.
"""

import numpy as np


def conversion_rate(rewards) -> float:
    """
    Calcula a taxa média de conversão.

    Parameters
    ----------
    rewards : array-like
        Lista ou array contendo as recompensas (0 ou 1).

    Returns
    -------
    float
        Taxa média de conversão.
    """

    rewards = np.asarray(rewards)

    return float(np.mean(rewards))


def cumulative_reward(rewards) -> int:
    """
    Calcula a recompensa acumulada.

    Parameters
    ----------
    rewards : array-like
        Lista ou array contendo as recompensas.

    Returns
    -------
    int
        Soma total das recompensas.
    """

    rewards = np.asarray(rewards)

    return int(np.sum(rewards))


def relative_gain(baseline: float, challenger: float) -> float:
    """
    Calcula o ganho percentual em relação ao Baseline.

    Parameters
    ----------
    baseline : float
        Resultado do modelo Baseline.

    challenger : float
        Resultado do modelo Challenger.

    Returns
    -------
    float
        Ganho percentual.
    """

    if baseline == 0:
        raise ValueError("O valor do baseline não pode ser zero.")

    return ((challenger - baseline) / baseline) * 100