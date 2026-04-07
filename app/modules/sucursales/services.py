from typing import Optional

from sqlmodel import Session

from . import repositories
from .schemas import Sucursal, SucursalCreate


def _normalizar_texto(texto: str) -> str:
    return texto.strip()


def _validar_reglas_negocio(
    session: Session,
    data: SucursalCreate,
    id_actual: Optional[int] = None,
) -> dict:
    codigo = data.codigo.strip().upper()
    nombre = _normalizar_texto(data.nombre)
    ciudad = _normalizar_texto(data.ciudad)

    if not nombre:
        raise ValueError("El nombre de la sucursal no puede estar vacio")

    if not ciudad:
        raise ValueError("La ciudad no puede estar vacia")

    if data.capacidad_empleados < 5:
        raise ValueError("La capacidad minima operativa es de 5 empleados")

    if data.capacidad_empleados > 300:
        raise ValueError("La capacidad maxima operativa es de 300 empleados")

    existing_by_codigo = repositories.get_by_codigo(session, codigo)
    if existing_by_codigo and existing_by_codigo.id != id_actual:
        raise ValueError("Ya existe una sucursal con ese codigo")

    existing_active = repositories.find_active_by_nombre_ciudad(session, nombre, ciudad)
    if existing_active and existing_active.id != id_actual:
        raise ValueError("Ya existe una sucursal activa con el mismo nombre en esa ciudad")

    return {
        "codigo": codigo,
        "nombre": nombre,
        "ciudad": ciudad,
        "capacidad_empleados": data.capacidad_empleados,
        "activo": data.activo,
    }


def crear(session: Session, data: SucursalCreate) -> Sucursal:
    payload = _validar_reglas_negocio(session, data)
    return repositories.create(session, payload)


def obtener_todas_filtradas(
    session: Session,
    skip: int = 0,
    limit: int = 10,
    codigo: Optional[str] = None,
    nombre: Optional[str] = None,
    ciudad: Optional[str] = None,
    activo: Optional[bool] = None,
    capacidad_min: Optional[int] = None,
    capacidad_max: Optional[int] = None,
    id_min: Optional[int] = None,
    id_max: Optional[int] = None,
) -> list[Sucursal]:
    return repositories.list_all(
        session=session,
        skip=skip,
        limit=limit,
        codigo=codigo.strip().upper() if codigo else None,
        nombre=nombre.strip() if nombre else None,
        ciudad=ciudad.strip() if ciudad else None,
        activo=activo,
        capacidad_min=capacidad_min,
        capacidad_max=capacidad_max,
        id_min=id_min,
        id_max=id_max,
    )


def obtener_por_id(session: Session, sucursal_id: int) -> Optional[Sucursal]:
    return repositories.get_by_id(session, sucursal_id)


def obtener_por_codigo(session: Session, codigo: str) -> Optional[Sucursal]:
    return repositories.get_by_codigo(session, codigo.strip().upper())


def actualizar_total(
    session: Session,
    sucursal_id: int,
    data: SucursalCreate,
) -> Optional[Sucursal]:
    db_sucursal = repositories.get_by_id(session, sucursal_id)
    if not db_sucursal:
        return None

    payload = _validar_reglas_negocio(session, data, id_actual=sucursal_id)
    for key, value in payload.items():
        setattr(db_sucursal, key, value)

    return repositories.save(session, db_sucursal)


def desactivar(session: Session, sucursal_id: int) -> Optional[Sucursal]:
    db_sucursal = repositories.get_by_id(session, sucursal_id)
    if not db_sucursal:
        return None

    if not db_sucursal.activo:
        raise ValueError("La sucursal ya se encuentra desactivada")

    db_sucursal.activo = False
    return repositories.save(session, db_sucursal)


def activar(session: Session, sucursal_id: int) -> Optional[Sucursal]:
    db_sucursal = repositories.get_by_id(session, sucursal_id)
    if not db_sucursal:
        return None

    if db_sucursal.activo:
        raise ValueError("La sucursal ya se encuentra activa")

    db_sucursal.activo = True
    return repositories.save(session, db_sucursal)


def obtener_resumen(session: Session) -> dict:
    sucursales = repositories.list_without_pagination(session)
    total = len(sucursales)
    activas = sum(1 for sucursal in sucursales if sucursal.activo)
    inactivas = total - activas
    capacidad_total = sum(sucursal.capacidad_empleados for sucursal in sucursales)
    capacidad_promedio = capacidad_total / total if total > 0 else 0

    return {
        "total": total,
        "activas": activas,
        "inactivas": inactivas,
        "capacidad_total": capacidad_total,
        "capacidad_promedio": round(capacidad_promedio, 2),
    }
