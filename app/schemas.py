from pydantic import BaseModel


class UsuarioCreate(BaseModel):
    name: str
    email: str


class CategoriaCreate(BaseModel):
    name: str


class TransacaoCreate(BaseModel):
    description: str
    amount: float
    type: str
    category_id: int