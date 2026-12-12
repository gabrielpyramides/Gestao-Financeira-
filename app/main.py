from fastapi import FastAPI
from .database import engine
from .models import Base


from .rotas import (
    usuarios,
    categorias,
    transacoes
)

Base.metadata.create_all(bind=engine)

app = FastAPI(
title="Finance API"
)

app.include_router(usuarios.router)
app.include_router(categorias.router)
app.include_router(transacoes.router)

@app.get("/")
def root():
    return {"message": "Finance API Running"}