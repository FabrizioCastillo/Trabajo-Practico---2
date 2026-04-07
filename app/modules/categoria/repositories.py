from typing import Optional

from sqlmodel import Session, select

from .schemas import Categoria


def create(session: Session, payload: dict) -> Categoria:
    entity = Categoria(**payload)
    session.add(entity)
    session.commit()
    session.refresh(entity)
    return entity


def list_all(
    session: Session,
    skip: int,
    limit: int,
) -> list[Categoria]:
    statement = select(Categoria).offset(skip).limit(limit)
    return list(session.exec(statement))


def get_by_id(session: Session, categoria_id: int) -> Optional[Categoria]:
    return session.get(Categoria, categoria_id)


def get_by_codigo(session: Session, codigo: str) -> Optional[Categoria]:
    statement = select(Categoria).where(Categoria.codigo == codigo)
    return session.exec(statement).first()


def save(session: Session, entity: Categoria) -> Categoria:
    session.add(entity)
    session.commit()
    session.refresh(entity)
    return entity
