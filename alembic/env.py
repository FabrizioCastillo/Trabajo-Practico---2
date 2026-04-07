import sys
import os
from logging.config import fileConfig

from sqlalchemy import engine_from_config
from sqlalchemy import pool
from alembic import context

# =======================================================
# 1. AÑADIR LA RUTA DEL PROYECTO
# =======================================================
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

# Objeto de configuración de Alembic (¡Faltaba esta línea!)
config = context.config

# =======================================================
# 2. IMPORTACIONES DE SQLMODEL Y BASE DE DATOS
# =======================================================
from sqlmodel import SQLModel
from app.database import POSTGRES_URL

# Importar TODOS los modelos de tabla para que Alembic los detecte.
# (Asegúrate de que en cada schemas.py exista la clase con table=True)
from app.modules.categoria.schemas import Categoria
from app.modules.producto.schemas import Producto
from app.modules.clientes.schemas import Cliente
from app.modules.proveedores.schemas import Proveedor
from app.modules.sucursales.schemas import Sucursal
from app.modules.ventas.schemas import Venta

# =======================================================
# 3. CONFIGURAR URL Y METADATOS
# =======================================================
config.set_main_option("sqlalchemy.url", POSTGRES_URL.replace("%", "%%"))
target_metadata = SQLModel.metadata

# Configuración de los logs de Python
if config.config_file_name is not None:
    fileConfig(config.config_file_name)


def run_migrations_offline() -> None:
    """Run migrations in 'offline' mode.

    This configures the context with just a URL
    and not an Engine, though an Engine is acceptable
    here as well.  By skipping the Engine creation
    we don't even need a DBAPI to be available.

    Calls to context.execute() here emit the given string to the
    script output.

    """
    url = config.get_main_option("sqlalchemy.url")
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    """Run migrations in 'online' mode.

    In this scenario we need to create an Engine
    and associate a connection with the context.

    """
    connectable = engine_from_config(
        config.get_section(config.config_ini_section, {}),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:
        context.configure(
            connection=connection, target_metadata=target_metadata
        )

        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()