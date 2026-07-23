from pydantic import BaseModel, Field

class AutoInput(BaseModel):
    precio_actual: float= Field(...,gt=0.0, description="Precio actual del auto")
    kilometraje: int= Field(...,ge=0,le=1000000, description="Kilometraje del auto")
    duenos_previos:int= Field(..., ge=0, le=5, description="Número de dueños previos del auto")
    anios_antiguedad: int=  Field(..., ge=0, le=50, description="Años de antigüedad del auto")
    combustible: str=  Field(..., description="Tipo de combustible del auto")
    vendedor: str=  Field(..., description="Tipo de vendedor del auto")
    transmision: str=  Field(..., description="Tipo de transmisión del auto")

    class Config:
        json_schema_extra = {
            "example": {
                "precio_actual": 5.50,
                "kilometraje": 50000,
                "duenos_previos": 1,
                "anios_antiguedad": 5,
                "combustible": "Gasolina",
                "vendedor": "Agencia",
                "transmision": "Automática"
            }
        }


class PrediccionOutput(BaseModel):
    precio_predicho: float
    moneda: str=" Cientos de miles MXN"
    estatus: str= "Predicción realizada con éxito"