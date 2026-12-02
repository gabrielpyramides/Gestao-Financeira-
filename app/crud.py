from sqlalchemy.orm import Session
from . import models

def create_usuario(db: Session, user):
    db_usuario = models.Usuario(
        name=user.name,
        email=user.email
    )
    db.add(db_usuario)
    db.commit()
    db.refresh(db_usuario)
    return db_usuario

def get_usuario(db: Session):
    return db.query(models.Usuario).all()

