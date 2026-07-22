# Comando utilizados

# instalar la extension Jupyter en vscode

# Crear entorno
`python3 -m venv mi-entorno`

# iniciar entorno
`source mi-entorno/bin/activate`

# actulizar 
`python -m pip install --upgrade pip`

# installar lo requerimientos
`pip install -r requerimientos.txt`

# Para salir del entorno:
deactivate

# iniciar el API
`uvicorn main:app --reload 
--port 8000`