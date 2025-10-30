from fastapi import FastAPI

# Creamos la aplicación FastAPI
app = FastAPI(
    title="Supleo API",
    description="API para la plataforma de compras B2B del sector HORECA",
    version="0.1.0"
)

# Creamos una ruta GET en la raíz "/"
@app.get("/")
def read_root():
    return {"message": "Bienvenido a Supleo API 🚀"}
