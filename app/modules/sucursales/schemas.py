from sqlmodel import SQLModel, Field
from typing import Optional

class SucursalBase(SQLModel):
    codigo: str = Field(..., regex=r"^SUC-\d{2}$")
    nombre: str = Field(..., min_length=3, max_length=80)
    ciudad: str = Field(..., min_length=2, max_length=60)
    capacidad_empleados: int = Field(..., ge=1, le=500)
    activo: bool = True

# Modelo de Tabla para la BD
class Sucursal(SucursalBase, table=True):
    __tablename__ = "sucursales"
    id: Optional[int] = Field(default=None, primary_key=True)

class SucursalCreate(SucursalBase):
    pass

class SucursalUpdate(SQLModel):
    codigo: Optional[str] = Field(None, regex=r"^SUC-\d{2}$")
    nombre: Optional[str] = Field(None, min_length=3, max_length=80)
    ciudad: Optional[str] = Field(None, min_length=2, max_length=60)
    capacidad_empleados: Optional[int] = Field(None, ge=1, le=500)
    activo: Optional[bool] = None

class SucursalRead(SucursalBase):
    id: int

class SucursalEstadoResponse(SQLModel):
    id: int
    codigo: str
    activo: bool

class SucursalResumenResponse(SQLModel):
    total: int
    activas: int
    inactivas: int
    capacidad_total: int
    capacidad_promedio: float
