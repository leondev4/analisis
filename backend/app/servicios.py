import joblib
import pandas as pd
from pathlib import Path
from app.esquema import AutoInput

class ValuadorServicio:

    def __init__(self):
        ruta_actual = Path(__file__).resolve()
        ruta_modelo = ruta_actual.parents[2] / "models" / "modelo_precio_autos.pkl"

        try:
            self.modelo = joblib.load(ruta_modelo)
            print(f"Modelo cargado correctamente desde: {ruta_modelo}")
        except Exception as e:
            print(f"Error al cargar el modelo desde {ruta_modelo}: {e}")
            self.modelo = None

    def predecir_precio(self, auto_input: AutoInput)-> float:

        if not self.modelo:
            raise RuntimeError("El modelo no está cargado. No se puede realizar la predicción.")


        #converit los datos  de entrada a un diccionario
        diccionario_datos = auto_input.model_dump()

        #  Creamos un dataFrame
        df_input = pd.DataFrame([diccionario_datos])

        # Realizamos la predicción
        prediccion = self.modelo.predict(df_input)

        return round(float(prediccion[0]),2)

servicio_valuador = ValuadorServicio()