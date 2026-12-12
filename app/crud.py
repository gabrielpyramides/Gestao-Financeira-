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

def create_categoria(db: Session, category):
    db_categoria = models.Categoria(
        name=category.name
    )

    db.add(db_categoria)
    db.commit()
    db.refresh(db_categoria)

    return db_categoria


def get_categories(db: Session):
    return db.query(models.Categoria).all()

def create_transacao(db: Session, transacoes):
    db_transacao = models.Transacao(
        description=transacoes.description,
        amount=transacoes.amount,
        type=transacoes.type,
        category_id=transacoes.category_id
    )

    db.add(db_transacao)
    db.commit()
    db.refresh(db_transacao)

    return db_transacao


def get_transacao(db: Session):
    return db.query(models.Transacao).all()


def delete_transacao(db: Session, transaction_id: int):

    transacao = (
        db.query(models.Transacao)
        .filter(models.Transacao.id == transaction_id)
        .first()
    )

    if transacao:
        db.delete(transacao)
        db.commit()

    return transacao