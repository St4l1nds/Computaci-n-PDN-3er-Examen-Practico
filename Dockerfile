# Imagen base ligera de Python
FROM python:3.12-slim

# Evita archivos .pyc y fuerza salida sin buffer (mejores logs en Azure)
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# Instala dependencias primero (mejor uso de la cache de Docker)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copia el código de la aplicación
COPY . .

# Azure Web App for Containers inyecta la variable PORT.
# Si no existe (ejecución local), usa 8000 por defecto.
ENV PORT=8000
EXPOSE 8000

# Arranca el servidor escuchando en todas las interfaces
CMD ["sh", "-c", "uvicorn main:app --host 0.0.0.0 --port ${PORT}"]
