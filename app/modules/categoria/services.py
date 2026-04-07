from typing import Optional

from sqlmodel import Session

from . import repositories
from .schemas import Categoria, CategoriaCreate


def crear(session: Session, data: CategoriaCreate) -> Categoria:
    payload = data.model_dump()
    codigo = payload.get("codigo")

    if codigo:
        codigo = codigo.strip().upper()
        payload["codigo"] = codigo

        existing = repositories.get_by_codigo(session, codigo)
        if existing:
            raise ValueError("Ya existe una categoria con ese codigo")

    return repositories.create(session, payload)


def obtener_todas(session: Session, skip: int = 0, limit: int = 10) -> list[Categoria]:
    return repositories.list_all(session, skip, limit)


def obtener_por_id(session: Session, categoria_id: int) -> Optional[Categoria]:
    return repositories.get_by_id(session, categoria_id)


def actualizar_total(
    session: Session,
    categoria_id: int,
    data: CategoriaCreate,
) -> Optional[Categoria]:
    db_categoria = repositories.get_by_id(session, categoria_id)
    if not db_categoria:
        return None

    payload = data.model_dump()
    codigo = payload.get("codigo")

    if codigo:
        codigo = codigo.strip().upper()
        payload["codigo"] = codigo
        existing = repositories.get_by_codigo(session, codigo)
        if existing and existing.id != categoria_id:
            raise ValueError("Ya existe una categoria con ese codigo")

    for key, value in payload.items():
        setattr(db_categoria, key, value)

    return repositories.save(session, db_categoria)


def desactivar(session: Session, categoria_id: int) -> Optional[Categoria]:
    db_categoria = repositories.get_by_id(session, categoria_id)
    if not db_categoria:
        return None

    db_categoria.activo = False
    return repositories.save(session, db_categoria)
