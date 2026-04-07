from sqlmodel import SQLModel, Field
from typing import Optional

class ClienteBase(SQLModel):
    codigo: str = Field(..., regex=r"^[A-Z]{3}-\d{2}$")
    nombre: str = Field(..., min_length=3, max_length=80)
    email: str = Field(..., regex=r"^[^\s@]+@[^\s@]+\.[^\s@]+$")
    limite_credito: float = Field(ge=0, le=500000)
    saldo_actual: float = Field(ge=0)
    activo: bool = True

# Modelo de Tabla para la BD
class Cliente(ClienteBase, table=True):
    __tablename__ = "clientes"
    id: Optional[int] = Field(default=None, primary_key=True)

class ClienteCreate(ClienteBase):
    pass

class ClienteUpdate(SQLModel):
    codigo: Optional[str] = Field(None, regex=r"^[A-Z]{3}-\d{2}$")
    nombre: Optional[str] = Field(None, min_length=3, max_length=80)
    email: Optional[str] = Field(None, regex=r"^[^\s@]+@[^\s@]+\.[^\s@]+$")
    limite_credito: Optional[float] = Field(None, ge=0, le=500000)
    saldo_actual: Optional[float] = Field(None, ge=0)
    activo: Optional[bool] = None

class ClienteRead(ClienteBase):
    id: int

class ClienteEstadoResponse(SQLModel):
    id: int
    codigo: str
    activo: bool

class ClienteDeudaResponse(SQLModel):
    id: int
    codigo: str
    saldo_actual: float
    limite_credito: float
    porcentaje_utilizado: float
    con_deuda: bool

class ClienteResumenResponse(SQLModel):
    total: int
    activos: int
    inactivos: int
    con_deuda: int
