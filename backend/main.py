from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
  title="Valuador de autos API",
  description="API para la predicción del precio de autos usados",
  version="1.0.0"
)

app.add_middleware(
  CORSMiddleware,
  allow_origins=["*"],
  allow_credentials=True,
  allow_methods=["*"],
  allow_headers=["*"],
)

@app.get("/")

def raiz():
  return {
    "message": "Bienvenido a la API de Valuador de autos, visita /docs para probar la API. "}

