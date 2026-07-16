"""
Arquivo de configuração do projeto.

Centraliza todas as constantes utilizadas durante o desenvolvimento.
"""

# ==========================================================
# CONFIGURAÇÕES GERAIS
# ==========================================================

RANDOM_STATE = 42

N_ARMS = 3


# ==========================================================
# OFERTAS
# ==========================================================

OFFERS = {
    0: "Premium Credit Card",
    1: "Personal Loan",
    2: "Term Deposit"
}


# ==========================================================
# POLÍTICA BASELINE
# ==========================================================

# Oferta fixa utilizada como comparação
BASELINE_ARM = 1


# ==========================================================
# AMBIENTE DE SIMULAÇÃO
# ==========================================================

# Taxa média de conversão observada no Bank Marketing Dataset
BASE_CONVERSION = 0.1127


# Probabilidade de sucesso de cada oferta simulada
ARM_SUCCESS_PROBABILITIES = {
    0: BASE_CONVERSION * 0.80,
    1: BASE_CONVERSION * 1.00,
    2: BASE_CONVERSION * 1.20
}