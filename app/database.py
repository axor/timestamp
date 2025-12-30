from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Base para nuestras clases de modelos
Base = declarative_base()

# Archivo SQLite en la raíz del proyecto
DATABASE_URL = "sqlite:///./timestamps.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False},  # necesario para SQLite en algunos contextos
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
