from typing import Optional

from sqlmodel import Session, select

from .schemas import Proveedor


def create(session: Session, payload: dict) -> Proveedor:
    entity = Proveedor(**payload)
    session.add(entity)
    session.commit()
    session.refresh(entity)
    return entity


def list_all(
    session: Session,
    skip: int,
    limit: int,
    codigo: Optional[str] = None,
    descripcion: Optional[str] = None,
    activo: Optional[bool] = None,
    id_min: Optional[int] = None,
    id_max: Optional[int] = None,
) -> list[Proveedor]:
    statement = select(Proveedor)

    if codigo:
        statement = statement.where(Proveedor.codigo == codigo)
    if descripcion:
        statement = statement.where(Proveedor.descripcion.ilike(f"%{descripcion}%"))
    if activo is not None:
        statement = statement.where(Proveedor.activo == activo)
    if id_min is not None:
        statement = statement.where(Proveedor.id >= id_min)
    if id_max is not None:
        statement = statement.where(Proveedor.id <= id_max)

    statement = statement.offset(skip).limit(limit)
    return list(session.exec(statement))


def get_by_id(session: Session, proveedor_id: int) -> Optional[Proveedor]:
    return session.get(Proveedor, proveedor_id)


def get_by_codigo(session: Session, codigo: str) -> Optional[Proveedor]:
    statement = select(Proveedor).where(Proveedor.codigo == codigo)
    return session.exec(statement).first()


def save(session: Session, entity: Proveedor) -> Proveedor:
    session.add(entity)
    session.commit()
    session.refresh(entity)
    return entity
