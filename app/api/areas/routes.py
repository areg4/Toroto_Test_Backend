from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.areas.application.use_case import CreateAreaUseCase, GetAllAreasUseCase
from app.api.areas.exceptions import DuplicateAreaError, AreaNotFound
from app.api.areas.postgres_repository import AreasPostgresRepository
from app.api.areas.schemas import AreaCreate, ResponseData
from app.database import get_db

router = APIRouter(prefix="/areas", tags=["areas"])

def get_areas_repository():
    return AreasPostgresRepository()

@router.get("/", responses={200: {"model": ResponseData}, 404: {"model": ResponseData}, 500: {"model": ResponseData}})
async def get_areas(db: AsyncSession = Depends(get_db), repository = Depends(get_areas_repository)):
    try:
        use_case = GetAllAreasUseCase(repository) 
        return ResponseData(
            success=True,
            data=await use_case.execute(db)
        )
    except AreaNotFound as e: 
        raise HTTPException(status_code=404, detail=ResponseData(success=False, error=str(e)).model_dump())
    except Exception as e:
        raise HTTPException(status_code=500, detail=ResponseData(success=False, error=str(e)).model_dump())

@router.post("/", responses={200: {"model": ResponseData}, 400: {"model": ResponseData}, 500: {"model": ResponseData}})
async def create_area(area: AreaCreate, db: AsyncSession = Depends(get_db), repository = Depends(get_areas_repository)):
    try:
        use_case = CreateAreaUseCase(repository) 
        return ResponseData(
            success=True,
            data=await use_case.execute(area, db) 
        )
    except DuplicateAreaError as e:
        raise HTTPException(status_code=400, detail=ResponseData(success=False, error=str(e)).model_dump())
    except Exception as e:
        raise HTTPException(status_code=500, detail=ResponseData(success=False, error=str(e)).model_dump())