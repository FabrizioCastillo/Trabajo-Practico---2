from typing import List

from fastapi import APIRouter, Depends, HTTPException, Path, Query, status
from sqlmodel import Session

from app.database import get_session
from . import schemas, services

router = APIRouter(prefix="/categorias", tags=["Categorias"])


@router.post("/", response_model=schemas.CategoriaRead, status_code=status.HTTP_201_CREATED)
def alta_categoria(
    categoria: schemas.CategoriaCreate,
    session: Session = Depends(get_session),
):
    try:
        return services.crear(session, categoria)
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc))


@router.get("/", response_model=List[schemas.CategoriaRead], status_code=status.HTTP_200_OK)
def listar_categorias(
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=50),
    session: Session = Depends(get_session),
):
    return services.obtener_todas(session, skip, limit)


@router.get("/{id}", response_model=schemas.CategoriaRead, status_code=status.HTTP_200_OK)
def detalle_categoria(
    id: int = Path(..., gt=0),
    session: Session = Depends(get_session),
):
    categoria = services.obtener_por_id(session, id)
    if not categoria:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Categoria no encontrada")
    return categoria


@router.put("/{id}", response_model=schemas.CategoriaRead, status_code=status.HTTP_200_OK)
def actualizar_categoria(
    categoria: schemas.CategoriaCreate,
    id: int = Path(..., gt=0),
    session: Session = Depends(get_session),
):
    try:
        actualizada = services.actualizar_total(session, id, categoria)
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc))

    if not actualizada:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Categoria no encontrada")
    return actualizada


@router.put("/{id}/desactivar", response_model=schemas.CategoriaRead, status_code=status.HTTP_200_OK)
def borrado_logico(
    id: int = Path(..., gt=0),
    session: Session = Depends(get_session),
):
    desactivada = services.desactivar(session, id)
    if not desactivada:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Categoria no encontrada")
    return desactivada
