from typing import Optional

from sqlmodel import Session, select

from .schemas import Venta


def create(session: Session, payload: dict) -> Venta:
    entity = Venta(**payload)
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
) -> list[Venta]:
    statement = select(Venta)

    if codigo:
        statement = statement.where(Venta.codigo == codigo)
    if descripcion:
        statement = statement.where(Venta.descripcion.ilike(f"%{descripcion}%"))
    if activo is not None:
        statement = statement.where(Venta.activo == activo)
    if id_min is not None:
        statement = statement.where(Venta.id >= id_min)
    if id_max is not None:
        statement = statement.where(Venta.id <= id_max)

    statement = statement.offset(skip).limit(limit)
    return list(session.exec(statement))


def get_by_id(session: Session, venta_id: int) -> Optional[Venta]:
    return session.get(Venta, venta_id)


def get_by_codigo(session: Session, codigo: str) -> Optional[Venta]:
    statement = select(Venta).where(Venta.codigo == codigo)
    return session.exec(statement).first()


def save(session: Session, entity: Venta) -> Venta:
    session.add(entity)
    session.commit()
    session.refresh(entity)
    return entity
