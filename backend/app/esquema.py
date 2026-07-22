from pydatic import BaseModel, Field

class AutoInput(BaseModel):
  precio_actual:float = Field(..., gt=0.0, description="Precio actual del auto en cientos de miles de pesos")
  kilometraje:int = Field(..., ge=0.0, le=1000000 description="Kilometraje del auto")
  duenos_previos:int = Field(..., ge=0, le=5, description="Número de dueños previos del auto")
  antiguedad_anios:int = Field(..., ge=0, le=50, description="Antigüedad del auto en años")
  combustible:str = Field(..., description="Tipo de combustible del auto")
  vendedor:str = Field(..., description="Tipo de vendedor del auto")
  transmision:str = Field(..., description="Tipo de transmisión del auto")
  class Config:
    schema_extra = {
      "example": {
        "precio_actual": 5.50,
        "kilometraje": 50000,
        "duenos_previos": 1,
        "antiguedad_anios": 5,
        "combustible": "Gasolina",
        "vendedor": "Agencia",
        "transmision": "Automática"
      }
    }