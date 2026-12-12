from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ..database import get_db
from .. import crud, schemas

router = APIRouter(
    prefix="/categories",
    tags=["Categories"]
)


@router.post("/")
def create_category(
    category: schemas.CategoriaCreate,
    db: Session = Depends(get_db)
):
    return crud.create_category(
        db,
        category
    )


@router.get("/")
def get_categories(
    db: Session = Depends(get_db)
):
    return crud.get_categories(db)