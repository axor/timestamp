from flask import Flask, redirect
from .database import Base, engine, SessionLocal
from .models import Event

# Asegura que las tablas existan
Base.metadata.create_all(bind=engine)

# Crea la app de Flask
app = Flask(__name__)

@app.route("/", methods=["GET"])
def index():
    # Página sencilla con un botón para crear un timestamp
    return """
    <!doctype html>
    <html>
    <head>
        <meta charset="utf-8">
        <title>Timestamp Demo</title>
    </head>
    <body>
        <h1>Registrar timestamp</h1>
        <form method="post" action="/add_event">
            <button type="submit">Guardar timestamp</button>
        </form>
    </body>
    </html>
    """

@app.route("/add_event", methods=["POST"])
def add_event():
    # Crea un registro en la tabla events
    db = SessionLocal()
    try:
        event = Event(
            source="web",
            description="Evento creado desde la página web"
        )
        db.add(event)
        db.commit()
    finally:
        db.close()

    # Redirige de nuevo a la página principal
    return redirect("/")

if __name__ == "__main__":
    # Ejecuta el servidor en modo debug (útil en desarrollo)
    app.run(debug=True)