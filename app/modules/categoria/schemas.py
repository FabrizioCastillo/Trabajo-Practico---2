from sqlmodel import SQLModel, Field
from typing import Optional

class CategoriaBase(SQLModel):
    # Solo dejamos el regex y el min_length. Borramos los ejemplos.
    # Pydantic v1 (cambiÃ¡ pattern por regex)
    codigo: Optional[str] = Field(None, regex=r"^[A-Z]{3}-\d{2}$")
    descripcion: str = Field(..., min_length=3)
    activo: bool = True
# Modelo de Tabla para la BD
class Categoria(CategoriaBase, table=True):
    __tablename__ = "categorias"
    id: Optional[int] = Field(default=None, primary_key=True)

class CategoriaCreate(CategoriaBase):
    pass

class CategoriaUpdate(SQLModel):
    codigo: Optional[str] = Field(None, regex=r"^[A-Z]{3}-\d{2}$")
    descripcion: Optional[str] = Field(None, min_length=3)
    activo: Optional[bool] = None

class CategoriaRead(CategoriaBase):
    id: int
