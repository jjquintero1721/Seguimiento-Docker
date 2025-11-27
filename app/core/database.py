from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from app.core.config import settings

# Crea el motor de conexión a la base de datos usando la URL del archivo .env
engine = create_engine(settings.DATABASE_URL)

# Crea una fábrica de sesiones para interactuar con la base de datos
# autocommit=False → evita commits automáticos
# autoflush=False → evita que SQLAlchemy envíe datos antes de tiempo
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Clase base para los modelos de SQLAlchemy (tablas)
Base = declarative_base()
