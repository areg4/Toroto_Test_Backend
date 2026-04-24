# Toroto Test Backend

Este proyecto es un backend diseñado para gestionar áreas e intervenciones geoespaciales. Utiliza Python, FastAPI y SQLAlchemy para la lógica de negocio y PostgreSQL como base de datos.

## Developer Info
- Gerardo Gudiño García
- 24/04/2026

## Requisitos

- Python 3.9+
- Docker y Docker Compose

## Instalación y Configuración

1. Clona este repositorio:
   ```bash
   git clone
   cd Toroto_Test_Backend
   ```

2. Crea y activa un entorno virtual:
   ```bash
   python -m venv venv
   # En Windows
   .\venv\Scripts\activate
   # En Linux/Mac
   source venv/bin/activate
   ```

3. Instala las dependencias:
   ```bash
   pip install -r requirements.txt
   ```

4. Configura la base de datos y levanta los servicios con Docker:
   ```bash
   docker-compose up --build -d
   ```

5. Aplica las migraciones:
   Al correr el docker compose, las migraciones se hacen en automático.
   En caso de que no, correr el sigueinte comando
   ```bash
   alembic upgrade head
   ```
   

## Ejecución

1. Inicia el servidor:
   ```bash
   uvicorn app.main:app --reload
   ```

   o con:
   ```bash
   fastapi dev .\app\main.py      
   ```

2. Accede a la documentación interactiva de la API en:
   [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

## Tests

Ejecuta los tests con:
```bash
python -m unittest discover -v
```

## Estructura del Proyecto

- `app/`: Contiene la lógica de negocio y las rutas de la API.
- `alembic/`: Configuración y scripts de migración de la base de datos.
- `geospatial_interventions_dataset.json`: Archivo con el dataset base
- `frontend`: Aplicación sencilla para realizar consultas. Se recomienda usar mejor la interfaz de la Docu.
