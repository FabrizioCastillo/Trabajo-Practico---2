from sqlmodel import SQLModel, Field
from typing import Optional

class VentaBase(SQLModel):
    codigo: str = Field(..., regex=r"^[A-Z]{3}-\d{2}$")
    descripcion: str = Field(..., min_length=3, max_length=100)
    activo: bool = True

# Modelo de Tabla para la BD
class Venta(VentaBase, table=True):
    __tablename__ = "ventas"
    id: Optional[int] = Field(default=None, primary_key=True)

class VentaCreate(VentaBase):
    pass

class VentaUpdate(SQLModel):
    codigo: Optional[str] = Field(None, regex=r"^[A-Z]{3}-\d{2}$")
    descripcion: Optional[str] = Field(None, min_length=3, max_length=100)
    activo: Optional[bool] = None

class VentaRead(VentaBase):
    id: int

class VentaEstadoResponse(SQLModel):
    id: int
    codigo: str
    activo: bool

class VentaResumenResponse(SQLModel):
    total: int
    activas: int
    inactivas: int
