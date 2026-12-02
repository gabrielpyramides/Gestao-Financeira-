from sqlalchemy import Column, Integer, String, ForeignKey, Float
from .database import Base


class Usuario(Base):
    __tablename__ = "usuarios"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True)


class Categoria(Base):
    __tablename__ = "categorias"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)

class Transacao(Base):
    __tablename__ = "transacoes"
    id = Column(Integer, primary_key=True)
    description = Column(String, nullable=False)
    amount = Column(Float, nullable=False)
    type = Column(String, nullable=False)
    category_id = Column(
        Integer,
        ForeignKey("categorias.id")
    )