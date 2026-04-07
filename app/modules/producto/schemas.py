from sqlmodel import SQLModel, Field
from typing import Optional

# Base para las validaciones y columnas comunes
class ProductoBase(SQLModel):
    nombre: str = Field(..., min_length=1, max_length=100)
    categoria: str = Field(..., regex=r"^[A-Z]{3}-\d{2}$")
    precio: float = Field(gt=0)
    stock: int = Field(ge=0)
    stock_minimo: int = Field(ge=0)
    activo: bool = Field(default=True)

# El modelo que serÃ¡ la tabla en PostgreSQL
class Producto(ProductoBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)

class ProductoCreate(ProductoBase):
    pass

class ProductoUpdate(SQLModel):
    nombre: Optional[str] = None
    categoria: Optional[str] = Field(None, regex=r"^[A-Z]{3}-\d{2}$")
    precio: Optional[float] = Field(None, gt=0)
    stock: Optional[int] = Field(None, ge=0)
    stock_minimo: Optional[int] = Field(None, ge=0)
    activo: Optional[bool] = None

class ProductoRead(ProductoBase):
    id: int 

class ProductoStockResponse(SQLModel):
    stock: int
    bajo_stock_minimo: bool
    activo: bool
