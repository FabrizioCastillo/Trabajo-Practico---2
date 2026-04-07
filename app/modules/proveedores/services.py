from typing import Optional

from sqlmodel import Session

from . import repositories
from .schemas import Proveedor, ProveedorCreate


def crear(session: Session, data: ProveedorCreate) -> Proveedor:
    payload = data.model_dump()
    payload["codigo"] = payload["codigo"].strip().upper()

    existing = repositories.get_by_codigo(session, payload["codigo"])
    if existing:
        raise ValueError("Ya existe un proveedor con ese codigo")

    return repositories.create(session, payload)


def obtener_todas_filtradas(
    session: Session,
    skip: int = 0,
    limit: int = 10,
    codigo: Optional[str] = None,
    descripcion: Optional[str] = None,
    activo: Optional[bool] = None,
    id_min: Optional[int] = None,
    id_max: Optional[int] = None,
) -> list[Proveedor]:
    return repositories.list_all(
        session=session,
        skip=skip,
        limit=limit,
        codigo=codigo.strip().upper() if codigo else None,
        descripcion=descripcion.strip() if descripcion else None,
        activo=activo,
        id_min=id_min,
        id_max=id_max,
    )


def obtener_por_id(session: Session, proveedor_id: int) -> Optional[Proveedor]:
    return repositories.get_by_id(session, proveedor_id)


def actualizar_total(
    session: Session,
    proveedor_id: int,
    data: ProveedorCreate,
) -> Optional[Proveedor]:
    db_proveedor = repositories.get_by_id(session, proveedor_id)
    if not db_proveedor:
        return None

    payload = data.model_dump()
    payload["codigo"] = payload["codigo"].strip().upper()

    existing = repositories.get_by_codigo(session, payload["codigo"])
    if existing and existing.id != proveedor_id:
        raise ValueError("Ya existe un proveedor con ese codigo")

    for key, value in payload.items():
        setattr(db_proveedor, key, value)

    return repositories.save(session, db_proveedor)


def desactivar(session: Session, proveedor_id: int) -> Optional[Proveedor]:
    db_proveedor = repositories.get_by_id(session, proveedor_id)
    if not db_proveedor:
        return None

    db_proveedor.activo = False
    return repositories.save(session, db_proveedor)
