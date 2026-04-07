from sqlmodel import SQLModel, Field
from typing import Optional

class ProveedorBase(SQLModel):
    codigo: str = Field(..., regex=r"^[A-Z]{3}-\d{2}$")
    descripcion: str = Field(..., min_length=3)
    activo: bool = True

# Modelo de Tabla para la BD
class Proveedor(ProveedorBase, table=True):
    __tablename__ = "proveedores"
    id: Optional[int] = Field(default=None, primary_key=True)

class ProveedorCreate(ProveedorBase):
    pass

class ProveedorUpdate(SQLModel):
    codigo: Optional[str] = Field(None, regex=r"^[A-Z]{3}-\d{2}$")
    descripcion: Optional[str] = Field(None, min_length=3)
    activo: Optional[bool] = None

class ProveedorRead(ProveedorBase):
    id: int
