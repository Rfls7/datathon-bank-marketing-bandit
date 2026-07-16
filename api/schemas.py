"""
Schemas utilizados pela API.

Datathon FIAP - Machine Learning Engineering
"""

from pydantic import BaseModel, Field


class CustomerData(BaseModel):
    """
    Dados recebidos pela API.

    Nesta versão do projeto, as informações do cliente
    são recebidas para manter a interface preparada para
    futuras versões contextuais do algoritmo.
    """

    age: int = Field(..., ge=18, le=100, example=45)

    campaign: int = Field(..., ge=1, example=2)

    previous: int = Field(..., ge=0, example=0)

    housing_yes: bool = Field(..., example=True)

    class Config:
        json_schema_extra = {
            "example": {
                "age": 45,
                "campaign": 2,
                "previous": 1,
                "housing_yes": True
            }
        }


class RecommendationResponse(BaseModel):
    """
    Resposta da API.
    """

    recommended_offer: str

    estimated_conversion: float

    algorithm: str

    message: str