from typing import Optional

from sqlmodel import Session

from . import repositories
from .schemas import Venta, VentaCreate


def _normalizar_texto(texto: str) -> str:
    return texto.strip()


def _validar_reglas_negocio(
    session: Session,
    data: VentaCreate,
    id_actual: Optional[int] = None,
) -> dict:
    codigo = data.codigo.strip().upper()
    descripcion = _normalizar_texto(data.descripcion)

    if not descripcion:
        raise ValueError("La descripcion no puede estar vacia")

    existing = repositories.get_by_codigo(session, codigo)
    if existing and existing.id != id_actual:
        raise ValueError("Ya existe una venta con ese codigo")

    return {
        "codigo": codigo,
        "descripcion": descripcion,
        "activo": data.activo,
    }


def crear(session: Session, data: VentaCreate) -> Venta:
    payload = _validar_reglas_negocio(session, data)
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
) -> list[Venta]:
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


def obtener_por_id(session: Session, venta_id: int) -> Optional[Venta]:
    return repositories.get_by_id(session, venta_id)


def obtener_por_codigo(session: Session, codigo: str) -> Optional[Venta]:
    return repositories.get_by_codigo(session, codigo.strip().upper())


def actualizar_total(session: Session, venta_id: int, data: VentaCreate) -> Optional[Venta]:
    db_venta = repositories.get_by_id(session, venta_id)
    if not db_venta:
        return None

    payload = _validar_reglas_negocio(session, data, id_actual=venta_id)
    for key, value in payload.items():
        setattr(db_venta, key, value)

    return repositories.save(session, db_venta)


def desactivar(session: Session, venta_id: int) -> Optional[Venta]:
    db_venta = repositories.get_by_id(session, venta_id)
    if not db_venta:
        return None

    db_venta.activo = False
    return repositories.save(session, db_venta)


def activar(session: Session, venta_id: int) -> Optional[Venta]:
    db_venta = repositories.get_by_id(session, venta_id)
    if not db_venta:
        return None

    db_venta.activo = True
    return repositories.save(session, db_venta)


def obtener_resumen(session: Session) -> dict:
    ventas = repositories.list_all(session, 0, 100000)
    total = len(ventas)
    activas = sum(1 for venta in ventas if venta.activo)
    inactivas = total - activas
    return {"total": total, "activas": activas, "inactivas": inactivas}
