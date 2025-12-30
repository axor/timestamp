from .database import Base, engine, SessionLocal
from .models import Event
import os

def init_db():
    # Crea la BD solo si no existe
    if not os.path.exists("timestamps.db"):
        Base.metadata.create_all(bind=engine)
        print("Base de datos creada.")
    else:
        print("Base de datos ya existe. No se creó nada.")

def list_events():
    db = SessionLocal()
    try:
        events = db.query(Event).all()
        for e in events:
            print(e.id, e.created_at, e.source, e.description)
    finally:
        db.close()

if __name__ == "__main__":
    init_db()
    list_events()
