#!/bin/bash
set -e

echo "Aplicando migraciones..."
alembic upgrade head

echo "Cargando datos..."
python app/load_data.py

echo "Iniciando servidor..."
uvicorn app.main:app --host 0.0.0.0 --port 8000