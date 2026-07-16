"""
Serviços da API.

Responsável por carregar o modelo treinado e
retornar a recomendação da melhor oferta.
"""

import pickle
from pathlib import Path

from api.schemas import CustomerData


# ==========================================================
# CAMINHOS
# ==========================================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

MODEL_PATH = PROJECT_ROOT / "models" / "thompson_model.pkl"


# ==========================================================
# OFERTAS
# ==========================================================

OFFERS = {
    0: "Premium Credit Card",
    1: "Personal Loan",
    2: "Term Deposit"
}


# ==========================================================
# CARREGA O MODELO UMA ÚNICA VEZ
# ==========================================================

with open(MODEL_PATH, "rb") as f:
    bandit = pickle.load(f)


# ==========================================================
# SERVIÇO
# ==========================================================

def recommend_offer(customer: CustomerData):
    """
    Retorna a melhor oferta utilizando
    o modelo treinado.

    Parameters
    ----------
    customer : CustomerData

    Returns
    -------
    dict
    """

    # Nesta implementação foi utilizado Thompson Sampling NÃO CONTEXTUAL.
    # Assim, os atributos do cliente são recebidos pela API,
    # porém ainda não influenciam a decisão.
    # Em uma evolução do projeto, seria possível substituir
    # pelo Contextual Thompson Sampling.

    conversion_rates = bandit.estimated_conversion_rates()

    best_arm = conversion_rates.argmax()

    return {

        "recommended_offer": OFFERS[best_arm],

        "estimated_conversion": round(
            float(conversion_rates[best_arm]),
            4
        ),

        "algorithm": "Thompson Sampling",

        "message": "Recommendation generated successfully."

    }
    