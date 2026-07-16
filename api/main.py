"""
API para recomendação de ofertas utilizando Thompson Sampling.

Datathon FIAP - Machine Learning Engineering
"""

from fastapi import FastAPI

from api.schemas import CustomerData, RecommendationResponse
from api.service import recommend_offer


app = FastAPI(
    title="Bank Marketing Recommendation API",
    description="""
API desenvolvida para o Datathon da Pós-Tech FIAP.

Esta API utiliza o algoritmo Thompson Sampling para recomendar
a melhor oferta bancária de forma adaptativa.

## Endpoints

- **GET /** → Informações da API
- **GET /health** → Verifica se a API e o modelo estão disponíveis
- **POST /recommend** → Retorna a oferta recomendada para um cliente

""",
    version="1.0.0",
    contact={
        "name": "Equipe Datathon FIAP"
    },
    license_info={
        "name": "MIT"
    }
)


@app.get("/")
def home():
    """
    Endpoint inicial.
    """

    return {
        "message": "Bank Marketing Recommendation API",
        "algorithm": "Thompson Sampling",
        "status": "running"
    }

@app.get("/health")
def health():
    """
    Verifica a saúde da API e do modelo.
    """

    return {
        "status": "healthy",
        "model": "loaded",
        "algorithm": "Thompson Sampling"
    }

@app.post(
    "/recommend",
    response_model=RecommendationResponse
)
def recommend(customer: CustomerData):
    """
    Retorna a oferta recomendada para um cliente.
    """

    recommendation = recommend_offer(customer)

    return recommendation