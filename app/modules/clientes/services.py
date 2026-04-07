from typing import Optional

from sqlmodel import Session

from . import repositories
from .schemas import Cliente, ClienteCreate


def _normalizar_texto(texto: str) -> str:
    return texto.strip()


def _validar_reglas_negocio(
    session: Session,
    data: ClienteCreate,
    id_actual: Optional[int] = None,
) -> dict:
    codigo = data.codigo.strip().upper()
    nombre = _normalizar_texto(data.nombre)
    email = data.email.strip().lower()

    if not nombre:
        raise ValueError("El nombre no puede estar vacio")

    if data.saldo_actual > data.limite_credito:
        raise ValueError("El saldo actual no puede superar el limite de credito")

    existing_by_codigo = repositories.get_by_codigo(session, codigo)
    if existing_by_codigo and existing_by_codigo.id != id_actual:
        raise ValueError("Ya existe un cliente con ese codigo")

    existing_by_email = repositories.get_by_email(session, email)
    if existing_by_email and existing_by_email.id != id_actual:
        raise ValueError("Ya existe un cliente con ese email")

    return {
        "codigo": codigo,
        "nombre": nombre,
        "email": email,
        "limite_credito": data.limite_credito,
        "saldo_actual": data.saldo_actual,
        "activo": data.activo,
    }


def crear(session: Session, data: ClienteCreate) -> Cliente:
    payload = _validar_reglas_negocio(session, data)
    return repositories.create(session, payload)


def obtener_todas_filtradas(
    session: Session,
    skip: int = 0,
    limit: int = 10,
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
    return repositories.list_all(
        session=session,
        skip=skip,
        limit=limit,
        codigo=codigo.strip().upper() if codigo else None,
        nombre=nombre.strip() if nombre else None,
        email=email.strip().lower() if email else None,
        activo=activo,
        limite_min=limite_min,
        limite_max=limite_max,
        saldo_min=saldo_min,
        saldo_max=saldo_max,
        con_deuda=con_deuda,
        id_min=id_min,
        id_max=id_max,
    )


def obtener_por_id(session: Session, cliente_id: int) -> Optional[Cliente]:
    return repositories.get_by_id(session, cliente_id)


def obtener_por_codigo(session: Session, codigo: str) -> Optional[Cliente]:
    return repositories.get_by_codigo(session, codigo.strip().upper())


def actualizar_total(session: Session, cliente_id: int, data: ClienteCreate) -> Optional[Cliente]:
    db_cliente = repositories.get_by_id(session, cliente_id)
    if not db_cliente:
        return None

    payload = _validar_reglas_negocio(session, data, id_actual=cliente_id)
    for key, value in payload.items():
        setattr(db_cliente, key, value)

    return repositories.save(session, db_cliente)


def desactivar(session: Session, cliente_id: int) -> Optional[Cliente]:
    db_cliente = repositories.get_by_id(session, cliente_id)
    if not db_cliente:
        return None

    if db_cliente.saldo_actual > 0:
        raise ValueError("No se puede desactivar un cliente con deuda pendiente")

    db_cliente.activo = False
    return repositories.save(session, db_cliente)


def activar(session: Session, cliente_id: int) -> Optional[Cliente]:
    db_cliente = repositories.get_by_id(session, cliente_id)
    if not db_cliente:
        return None

    db_cliente.activo = True
    return repositories.save(session, db_cliente)


def obtener_estado_deuda(session: Session, cliente_id: int) -> Optional[dict]:
    cliente = repositories.get_by_id(session, cliente_id)
    if not cliente:
        return None

    porcentaje = 0.0
    if cliente.limite_credito > 0:
        porcentaje = round((cliente.saldo_actual / cliente.limite_credito) * 100, 2)

    return {
        "id": cliente.id,
        "codigo": cliente.codigo,
        "saldo_actual": cliente.saldo_actual,
        "limite_credito": cliente.limite_credito,
        "porcentaje_utilizado": porcentaje,
        "con_deuda": cliente.saldo_actual > 0,
    }


def obtener_resumen(session: Session) -> dict:
    clientes = repositories.list_without_pagination(session)
    total = len(clientes)
    activos = sum(1 for cliente in clientes if cliente.activo)
    inactivos = total - activos
    con_deuda = sum(1 for cliente in clientes if cliente.saldo_actual > 0)
    return {
        "total": total,
        "activos": activos,
        "inactivos": inactivos,
        "con_deuda": con_deuda,
    }
