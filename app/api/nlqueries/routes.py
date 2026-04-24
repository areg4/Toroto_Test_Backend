from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.nlqueries.schemas import NaturalLanguageQueryRequest, ResponseData
from app.api.nlqueries.service import query_parser_service
from app.database import get_db
from app.api.interventions.application.use_case import (
    GetAllInterventionsUseCase,
    GetNearestNeighborUseCase,
    GetWithinRadiusUseCase,
    GetWithinPolygonUseCase,
)
from app.api.interventions.postgres_repository import InterventionsPostgresRepository


router = APIRouter(prefix="/nlqueries", tags=["queries"])

def get_interventions_repository():
    return InterventionsPostgresRepository()


@router.post("/natural", responses={200: {"model": ResponseData}, 500: {"model": ResponseData}})
async def parse_natural_language_query(
    request: NaturalLanguageQueryRequest,
    db: AsyncSession = Depends(get_db),
    repository = Depends(get_interventions_repository)
):
    """
    Flujo para consultas en lenguaje natural:
    
    Este endpoint:
    1. Recibe una consulta en lenguaje natural
    2. La envía al servicio de parseo (actualmente mock, futuro LLM o servicio externo) para interpretar la consulta y parámetros
    3. Ejecuta la acción correspondiente basada en la respuesta del LLM (action)

    Preguntas frecuentes:
    - ¿Qué intervenciones ocurrieron dentro de un radio de 5 km de este punto?
    - ¿Cuál es la intervención más cercana a esta coordenada?
    - ¿Cuántas intervenciones ocurrieron en esta área el mes pasado?
        
    Ejemplo de request:
    {
        "query": "¿Qué intervenciones ocurrieron dentro de un radio de 5 km de este punto?",
        "latitude": 19.43,
        "longitude": -99.13,
        "coordinates": [
            [
              -103.43,
              20.6
            ],
            [
              -103.23,
              20.6
            ],
            [
              -103.23,
              20.76
            ],
            [
              -103.43,
              20.76
            ],
            [
              -103.43,
              20.6
            ]
        ]
    }
    
    Ejemplo de respuesta:
    {
        "action": "within_radius",
        "latitude": 19.43,
        "longitude": -99.13,
        "radius_km": 5,
        "coordinates": [
            [
              -103.43,
              20.6
            ],
            [
              -103.23,
              20.6
            ],
            [
              -103.23,
              20.76
            ],
            [
              -103.43,
              20.76
            ],
            [
              -103.43,
              20.6
            ]
        ],
        "start_date": "2026-01-01",
        "end_date": "2026-01-31"
    }
    """
    try:
        # Parsear lenguaje natural
        parsed = await query_parser_service.parse_natural_language(
            query=request.query,
            latitude=request.latitude,
            longitude=request.longitude
        )
        
        if parsed.action == "within_radius":
            use_case = GetWithinRadiusUseCase(repository)
            # TODO: Extraer radius_km de la respuesta si el LLM lo proporciona 
            # o la consulta inicial lo incluye o definir un valor por defecto
            radius_km = parsed.radius_km or 5.0
            return ResponseData(
                success=True,
                data=await use_case.execute(
                    lat=parsed.latitude,
                    lon=parsed.longitude,
                    radius=radius_km,
                    db=db
                )
            )
        
        elif parsed.action == "within_polygon":
            use_case = GetWithinPolygonUseCase(repository)
            # TODO: El LLM debería devolver el polygon_wkt 
            # o las coordenadas del polígono para consultas de este tipo, 
            # actualmente se mockea con un valor fijo
            return ResponseData(
                success=True,
                data=await use_case.execute(
                    polygon=parsed.coordinates,
                    db=db
                )
            )
        
        elif parsed.action == "nearest_neighbor":
            # TODO: El LLM debería devolver latitud y longitud para consultas de este tipo, 
            # actualmente se mockea con los valores de la consulta inicial
            use_case = GetNearestNeighborUseCase(repository)
            return ResponseData(
                success=True,
                data=await use_case.execute(
                    lat=parsed.latitude,
                    lon=parsed.longitude,
                    db=db
                )
            )
        
        elif parsed.action == "get_all":
            # Acción para obtener todas las intervenciones, sin parámetros adicionales
            use_case = GetAllInterventionsUseCase(repository)
            return ResponseData(
                success=True,
                data=await use_case.execute(db)
            )
        
        else:
            # Acción no reconocida
            return ResponseData(
                success=False,
                error=f"Unrecognized action: {parsed.action}"
            )
    except Exception as e:
        raise HTTPException(status_code=500, detail=ResponseData(success=False, error=str(e)).model_dump())