from sqlmodel import Session, select
from typing import List, Optional
from .schemas import Producto, ProductoCreate

def crear(session: Session, data: ProductoCreate) -> Producto:
    db_producto = Producto.model_validate(data)
    session.add(db_producto)
    session.commit()
    session.refresh(db_producto)
    return db_producto

def obtener_todos(session: Session, skip: int, limit: int) -> List[Producto]:
    statement = select(Producto).offset(skip).limit(limit)
    return session.exec(statement).all()

def obtener_por_id(session: Session, id: int) -> Optional[Producto]:
    return session.get(Producto, id)

def actualizar_total(session: Session, id: int, data: ProductoCreate) -> Optional[Producto]:
    db_producto = session.get(Producto, id)
    if not db_producto:
        return None
    
    # Actualizar campos
    update_data = data.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_producto, key, value)
        
    session.add(db_producto)
    session.commit()
    session.refresh(db_producto)
    return db_producto

def desactivar(session: Session, id: int) -> Optional[Producto]:
    db_producto = session.get(Producto, id)
    if not db_producto:
        return None
    
    db_producto.activo = False
    session.add(db_producto)
    session.commit()
    session.refresh(db_producto)
    return db_producto

def obtener_estado_stock(session: Session, id: int) -> Optional[dict]:
    producto = session.get(Producto, id)
    if not producto:
        return None

    alerta_stock = producto.stock < producto.stock_minimo

    return {
        "stock": producto.stock,
        "bajo_stock_minimo": alerta_stock,
        "activo": producto.activo,
    }
