from fastapi import APIRouter, HTTPException
from app.esquema import AutoInput, PrediccionOutput
from app.servicios import servicio_valuador

router =  APIRouter(prefix="/api/autos", tags=["Autos"])

@router.get("/status")
def verificar_estatus():
    return {
        "Servidor": "Activo",
        "Modelo_IA": "Modelo listo para ser usado"
    }


@router.post("/predecir", response_model=PrediccionOutput)
def predecir_precio(datos_auto: AutoInput):
    try:
        resultado_prediccion =  servicio_valuador.predecir_precio(datos_auto)
        return PrediccionOutput(precio_predicho= resultado_prediccion)
    except Exception as e:
        raise HTTPException(status_code=500,detail=f"Error al realizar la predicción: {str(e)}")