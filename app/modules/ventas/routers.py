from typing import List

from fastapi import APIRouter, Depends, HTTPException, Path, Query, status
from sqlmodel import Session

from app.database import get_session
from . import schemas, services

router = APIRouter(prefix="/ventas", tags=["Ventas"])


@router.post("/", response_model=schemas.VentaRead, status_code=status.HTTP_201_CREATED)
def alta_venta(
    venta: schemas.VentaCreate,
    session: Session = Depends(get_session),
):
    try:
        return services.crear(session, venta)
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc))


@router.get("/", response_model=List[schemas.VentaRead], status_code=status.HTTP_200_OK)
def listar_ventas(
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=50),
    codigo: str | None = Query(None, min_length=3, max_length=6),
    descripcion: str | None = Query(None, min_length=1, max_length=100),
    activo: bool | None = Query(None),
    id_min: int | None = Query(None, ge=1),
    id_max: int | None = Query(None, ge=1),
    session: Session = Depends(get_session),
):
    if id_min is not None and id_max is not None and id_min > id_max:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="id_min no puede ser mayor que id_max",
        )

    return services.obtener_todas_filtradas(
        session=session,
        skip=skip,
        limit=limit,
        codigo=codigo,
        descripcion=descripcion,
        activo=activo,
        id_min=id_min,
        id_max=id_max,
    )


@router.get("/resumen", response_model=schemas.VentaResumenResponse, status_code=status.HTTP_200_OK)
def resumen_ventas(session: Session = Depends(get_session)):
    return services.obtener_resumen(session)


@router.get("/codigo/{codigo}", response_model=schemas.VentaRead, status_code=status.HTTP_200_OK)
def detalle_venta_por_codigo(
    codigo: str = Path(..., min_length=3, max_length=6),
    session: Session = Depends(get_session),
):
    venta = services.obtener_por_codigo(session, codigo)
    if not venta:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Venta no encontrada")
    return venta


@router.get("/{id}", response_model=schemas.VentaRead, status_code=status.HTTP_200_OK)
def detalle_venta(
    id: int = Path(..., gt=0),
    session: Session = Depends(get_session),
):
    venta = services.obtener_por_id(session, id)
    if not venta:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Venta no encontrada")
    return venta


@router.put("/{id}", response_model=schemas.VentaRead, status_code=status.HTTP_200_OK)
def actualizar_venta(
    venta: schemas.VentaCreate,
    id: int = Path(..., gt=0),
    session: Session = Depends(get_session),
):
    try:
        actualizada = services.actualizar_total(session, id, venta)
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc))

    if not actualizada:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Venta no encontrada")
    return actualizada


@router.put("/{id}/desactivar", response_model=schemas.VentaRead, status_code=status.HTTP_200_OK)
def borrado_logico(
    id: int = Path(..., gt=0),
    session: Session = Depends(get_session),
):
    desactivada = services.desactivar(session, id)
    if not desactivada:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Venta no encontrada")
    return desactivada


@router.put("/{id}/activar", response_model=schemas.VentaEstadoResponse, status_code=status.HTTP_200_OK)
def activar_venta(
    id: int = Path(..., gt=0),
    session: Session = Depends(get_session),
):
    activada = services.activar(session, id)
    if not activada:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Venta no encontrada")
    return {"id": activada.id, "codigo": activada.codigo, "activo": activada.activo}
