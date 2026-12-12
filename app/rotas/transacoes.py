from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ..database import get_db
from .. import crud, schemas

router = APIRouter(
    prefix="/transactions",
    tags=["Transactions"]
)

@router.post("/")
def create_transacao(
    transacao: schemas.TransacaoCreate,
    db: Session = Depends(get_db)
):
    return crud.create_transacao(
        db,
        transacao
    )

@router.get("/")
def get_transacoes(
    db: Session = Depends(get_db)
):
    return crud.get_transacao(db)


@router.delete("/{transaction_id}")
def delete_transacao(
    transaction_id: int,
    db: Session = Depends(get_db)
):
    return crud.delete_transacao(
        db,
        transaction_id
    )