from sqlalchemy import Column, Integer, String
from .database import Base


class Usuario(Base):
    __tablename__ = "usarios"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True)


class Categoria(Base):
    __tablename__ = "categorias"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
