from typing import List

from fastapi import APIRouter, Depends, HTTPException, Path, Query, status
from sqlmodel import Session

from app.database import get_session
from . import schemas, services

router = APIRouter(prefix="/proveedores", tags=["Proveedores"])


@router.post("/", response_model=schemas.ProveedorRead, status_code=status.HTTP_201_CREATED)
def alta_proveedor(
    proveedor: schemas.ProveedorCreate,
    session: Session = Depends(get_session),
):
    try:
        return services.crear(session, proveedor)
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc))


@router.get("/", response_model=List[schemas.ProveedorRead], status_code=status.HTTP_200_OK)
def listar_proveedores(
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


@router.get("/{id}", response_model=schemas.ProveedorRead, status_code=status.HTTP_200_OK)
def detalle_proveedor(
    id: int = Path(..., gt=0),
    session: Session = Depends(get_session),
):
    proveedor = services.obtener_por_id(session, id)
    if not proveedor:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Proveedor no encontrado")
    return proveedor


@router.put("/{id}", response_model=schemas.ProveedorRead, status_code=status.HTTP_200_OK)
def actualizar_proveedor(
    proveedor: schemas.ProveedorCreate,
    id: int = Path(..., gt=0),
    session: Session = Depends(get_session),
):
    try:
        actualizada = services.actualizar_total(session, id, proveedor)
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc))

    if not actualizada:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Proveedor no encontrado")
    return actualizada


@router.put("/{id}/desactivar", response_model=schemas.ProveedorRead, status_code=status.HTTP_200_OK)
def borrado_logico(
    id: int = Path(..., gt=0),
    session: Session = Depends(get_session),
):
    desactivada = services.desactivar(session, id)
    if not desactivada:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Proveedor no encontrado")
    return desactivada
