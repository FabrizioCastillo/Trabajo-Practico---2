from typing import Optional

from sqlmodel import Session, select

from .schemas import Sucursal


def create(session: Session, payload: dict) -> Sucursal:
    entity = Sucursal(**payload)
    session.add(entity)
    session.commit()
    session.refresh(entity)
    return entity


def list_all(
    session: Session,
    skip: int,
    limit: int,
    codigo: Optional[str] = None,
    nombre: Optional[str] = None,
    ciudad: Optional[str] = None,
    activo: Optional[bool] = None,
    capacidad_min: Optional[int] = None,
    capacidad_max: Optional[int] = None,
    id_min: Optional[int] = None,
    id_max: Optional[int] = None,
) -> list[Sucursal]:
    statement = select(Sucursal)

    if codigo:
        statement = statement.where(Sucursal.codigo == codigo)
    if nombre:
        statement = statement.where(Sucursal.nombre.ilike(f"%{nombre}%"))
    if ciudad:
        statement = statement.where(Sucursal.ciudad.ilike(f"%{ciudad}%"))
    if activo is not None:
        statement = statement.where(Sucursal.activo == activo)
    if capacidad_min is not None:
        statement = statement.where(Sucursal.capacidad_empleados >= capacidad_min)
    if capacidad_max is not None:
        statement = statement.where(Sucursal.capacidad_empleados <= capacidad_max)
    if id_min is not None:
        statement = statement.where(Sucursal.id >= id_min)
    if id_max is not None:
        statement = statement.where(Sucursal.id <= id_max)

    statement = statement.offset(skip).limit(limit)
    return list(session.exec(statement))


def list_without_pagination(session: Session) -> list[Sucursal]:
    statement = select(Sucursal)
    return list(session.exec(statement))


def get_by_id(session: Session, sucursal_id: int) -> Optional[Sucursal]:
    return session.get(Sucursal, sucursal_id)


def get_by_codigo(session: Session, codigo: str) -> Optional[Sucursal]:
    statement = select(Sucursal).where(Sucursal.codigo == codigo)
    return session.exec(statement).first()


def find_active_by_nombre_ciudad(
    session: Session,
    nombre: str,
    ciudad: str,
) -> Optional[Sucursal]:
    statement = (
        select(Sucursal)
        .where(Sucursal.nombre == nombre)
        .where(Sucursal.ciudad == ciudad)
        .where(Sucursal.activo == True)
    )
    return session.exec(statement).first()


def save(session: Session, entity: Sucursal) -> Sucursal:
    session.add(entity)
    session.commit()
    session.refresh(entity)
    return entity
