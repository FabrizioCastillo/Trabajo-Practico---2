from typing import Optional

from sqlmodel import Session, select

from .schemas import Cliente


def create(session: Session, payload: dict) -> Cliente:
    entity = Cliente(**payload)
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
    email: Optional[str] = None,
    activo: Optional[bool] = None,
    limite_min: Optional[float] = None,
    limite_max: Optional[float] = None,
    saldo_min: Optional[float] = None,
    saldo_max: Optional[float] = None,
    con_deuda: Optional[bool] = None,
    id_min: Optional[int] = None,
    id_max: Optional[int] = None,
) -> list[Cliente]:
    statement = select(Cliente)

    if codigo:
        statement = statement.where(Cliente.codigo == codigo)
    if nombre:
        statement = statement.where(Cliente.nombre.ilike(f"%{nombre}%"))
    if email:
        statement = statement.where(Cliente.email.ilike(f"%{email}%"))
    if activo is not None:
        statement = statement.where(Cliente.activo == activo)
    if limite_min is not None:
        statement = statement.where(Cliente.limite_credito >= limite_min)
    if limite_max is not None:
        statement = statement.where(Cliente.limite_credito <= limite_max)
    if saldo_min is not None:
        statement = statement.where(Cliente.saldo_actual >= saldo_min)
    if saldo_max is not None:
        statement = statement.where(Cliente.saldo_actual <= saldo_max)
    if con_deuda is not None:
        if con_deuda:
            statement = statement.where(Cliente.saldo_actual > 0)
        else:
            statement = statement.where(Cliente.saldo_actual == 0)
    if id_min is not None:
        statement = statement.where(Cliente.id >= id_min)
    if id_max is not None:
        statement = statement.where(Cliente.id <= id_max)

    statement = statement.offset(skip).limit(limit)
    return list(session.exec(statement))


def list_without_pagination(session: Session) -> list[Cliente]:
    statement = select(Cliente)
    return list(session.exec(statement))


def get_by_id(session: Session, cliente_id: int) -> Optional[Cliente]:
    return session.get(Cliente, cliente_id)


def get_by_codigo(session: Session, codigo: str) -> Optional[Cliente]:
    statement = select(Cliente).where(Cliente.codigo == codigo)
    return session.exec(statement).first()


def get_by_email(session: Session, email: str) -> Optional[Cliente]:
    statement = select(Cliente).where(Cliente.email == email)
    return session.exec(statement).first()


def save(session: Session, entity: Cliente) -> Cliente:
    session.add(entity)
    session.commit()
    session.refresh(entity)
    return entity
