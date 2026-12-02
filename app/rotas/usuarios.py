from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ..database import get_db
from .. import crud, schemas

router = APIRouter(
    prefix="/usuarios",
    tags=["Usuarios"]
)


@router.post("/")
def create_usuario(
    user: schemas.UsuarioCreate,
    db: Session = Depends(get_db)
):
    return crud.create_usuario(db, user)


@router.get("/")
def get_usuario(
    db: Session = Depends(get_db)
):
    return crud.get_usuario(db)