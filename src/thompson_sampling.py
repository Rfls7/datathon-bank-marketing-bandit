"""
Implementação do algoritmo Thompson Sampling.

O Thompson Sampling é um algoritmo de Multi-Armed Bandit que
equilibra exploração e explotação utilizando distribuições Beta
para modelar a probabilidade de sucesso de cada oferta.
"""

import numpy as np


class ThompsonSampling:
    """
    Implementação do algoritmo Thompson Sampling.
    """

    def __init__(self, n_arms: int):
        """
        Inicializa o algoritmo.

        Parameters
        ----------
        n_arms : int
            Número de ofertas (braços) disponíveis.
        """

        self.n_arms = n_arms

        # Distribuições Beta começam em Beta(1,1)
        self.successes = np.ones(n_arms, dtype=int)
        self.failures = np.ones(n_arms, dtype=int)

    def select_arm(self) -> int:
        """
        Seleciona a próxima oferta utilizando Thompson Sampling.

        Returns
        -------
        int
            Índice da oferta selecionada.
        """

        samples = np.random.beta(
            self.successes,
            self.failures
        )

        return int(np.argmax(samples))

    def update(self, arm: int, reward: int) -> None:
        """
        Atualiza os parâmetros da distribuição Beta.

        Parameters
        ----------
        arm : int
            Oferta selecionada.

        reward : int
            Recompensa observada (0 ou 1).
        """

        if reward not in (0, 1):
            raise ValueError("Reward deve ser 0 ou 1.")

        if reward == 1:
            self.successes[arm] += 1
        else:
            self.failures[arm] += 1

    def get_parameters(self) -> dict:
        """
        Retorna os parâmetros atuais das distribuições Beta.

        Returns
        -------
        dict
        """

        return {
            "successes": self.successes.copy(),
            "failures": self.failures.copy()
        }

    def estimated_conversion_rates(self) -> np.ndarray:
        """
        Calcula a taxa de conversão estimada para cada oferta.

        Returns
        -------
        numpy.ndarray
        """

        return self.successes / (
            self.successes + self.failures
        )