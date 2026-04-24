
from fastapi import APIRouter, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import Depends
from app.api.areas.schemas import PolygonCoordinates
from app.api.interventions.schemas import InterventionCreate, ResponseData
from app.database import get_db
from app.api.interventions.postgres_repository import InterventionsPostgresRepository
from app.api.interventions.application.use_case import CreateInterventionUseCase, GetAllInterventionsUseCase, GetNearestNeighborUseCase, GetWithinPolygonUseCase, GetWithinRadiusUseCase
from app.api.interventions.exceptions import InterventionNotFound

router = APIRouter(prefix="/interventions", tags=["interventions"])

def get_interventions_repository():
    return InterventionsPostgresRepository()

@router.get("/", responses={200: {"model": ResponseData}, 404: {"model": ResponseData}, 500: {"model": ResponseData}})
async def get_interventions(db: AsyncSession = Depends(get_db), repository = Depends(get_interventions_repository)):
    try:
        use_case = GetAllInterventionsUseCase(repository) 
        return ResponseData(
            success=True,
            data=await use_case.execute(db)
        )
    except InterventionNotFound as e:
        raise HTTPException(status_code=404, detail=ResponseData(success=False, error=str(e)).model_dump())
    except Exception as e:
        raise HTTPException(status_code=500, detail=ResponseData(success=False, error=str(e)).model_dump())

@router.get("/nearest", responses={200: {"model": ResponseData}, 404: {"model": ResponseData}, 500: {"model": ResponseData}})
async def get_nearest_neighbor(lat: float, lon: float, db: AsyncSession = Depends(get_db), repository = Depends(get_interventions_repository)):
    try:
        use_case = GetNearestNeighborUseCase(repository) 
        return ResponseData(
            success=True,
            data=await use_case.execute(lat, lon, db)
        )
    except InterventionNotFound as e:
        raise HTTPException(status_code=404, detail=ResponseData(success=False, error=str(e)).model_dump()) 
    except Exception as e:  
        raise HTTPException(status_code=500, detail=ResponseData(success=False, error=str(e)).model_dump())

@router.get("/within_radius", responses={200: {"model": ResponseData}, 404: {"model": ResponseData}, 500: {"model": ResponseData}})
async def get_within_radius(lat: float, lon: float, radius: float, db: AsyncSession = Depends(get_db), repository = Depends(get_interventions_repository)):
    try:
        use_case = GetWithinRadiusUseCase(repository) 
        return ResponseData(
            success=True,
            data=await use_case.execute(lat, lon, radius, db)
        )
    except InterventionNotFound as e:
        raise HTTPException(status_code=404, detail=ResponseData(success=False, error=str(e)).model_dump())
    except Exception as e:
        raise HTTPException(status_code=500, detail=ResponseData(success=False, error=str(e)).model_dump())

@router.post("/within_polygon", responses={200: {"model": ResponseData}, 404: {"model": ResponseData}, 500: {"model": ResponseData}})
async def get_within_polygon(polygon: PolygonCoordinates, db: AsyncSession = Depends(get_db), repository = Depends(get_interventions_repository)):
    try:
        use_case = GetWithinPolygonUseCase(repository) 
        return ResponseData(
            success=True,
            data=await use_case.execute(polygon, db)
        )
    except InterventionNotFound as e:
        raise HTTPException(status_code=404, detail=ResponseData(success=False, error=str(e)).model_dump())
    except Exception as e:
        raise HTTPException(status_code=500, detail=ResponseData(success=False, error=str(e)).model_dump())
    
@router.post("/", responses={200: {"model": ResponseData}, 500: {"model": ResponseData}})
async def create_intervention(intervention: InterventionCreate, db: AsyncSession = Depends(get_db), repository = Depends(get_interventions_repository)):
    try:
        use_case = CreateInterventionUseCase(repository) 
        return ResponseData(
            success=True,
            data=await use_case.execute(intervention, db) 
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=ResponseData(success=False, error=str(e)).model_dump())