import os
from urllib.parse import quote_plus

from dotenv import load_dotenv
from sqlmodel import SQLModel, create_engine, Session

load_dotenv()

POSTGRES_USER = os.getenv("POSTGRES_USER", "postgres")
POSTGRES_PASSWORD = os.getenv("POSTGRES_PASSWORD", "")
POSTGRES_HOST = os.getenv("POSTGRES_HOST", "localhost")
POSTGRES_PORT = int(os.getenv("POSTGRES_PORT", "5432"))
POSTGRES_DB = os.getenv("POSTGRES_DB", "tp_fastapi")

# Permite definir URL completa desde entorno, útil para Alembic y despliegues.
POSTGRES_URL = os.getenv("POSTGRES_URL")

if not POSTGRES_URL:
    if not POSTGRES_PASSWORD or POSTGRES_PASSWORD == "tu_contraseña":
        raise RuntimeError(
            "Configura POSTGRES_PASSWORD (o POSTGRES_URL) antes de iniciar la app/Alembic."
        )

    # Escapa caracteres especiales (ej.: @, :, espacios) en la contraseña.
    POSTGRES_URL = (
        f"postgresql://{POSTGRES_USER}:{quote_plus(POSTGRES_PASSWORD)}"
        f"@{POSTGRES_HOST}:{POSTGRES_PORT}/{POSTGRES_DB}"
    )

engine = create_engine(POSTGRES_URL, echo=True)

def get_session():
    with Session(engine) as session:
        yield session

def create_db_and_tables():
    SQLModel.metadata.create_all(engine)