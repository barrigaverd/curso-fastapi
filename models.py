from pydantic import BaseModel

class Despesa(BaseModel):
    id: int | None = None
    descricao: str
    valor: float
    categoria: str
    paga: bool = False