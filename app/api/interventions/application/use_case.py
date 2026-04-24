from shapely import Polygon

from app.api.areas.schemas import PolygonCoordinates
from app.api.interventions.schemas import InterventionCreate
from app.api.interventions.repository import InterventionsRepository
from sqlalchemy.ext.asyncio import AsyncSession 

class GetAllInterventionsUseCase:
    def __init__(self, interventions_repository: InterventionsRepository):
        self.interventions_repository = interventions_repository

    async def execute(self, db: AsyncSession):
        return await self.interventions_repository.get_interventions(db)
    
class GetNearestNeighborUseCase:
    def __init__(self, interventions_repository: InterventionsRepository):
        self.interventions_repository = interventions_repository

    async def execute(self, lat: float, lon: float, db: AsyncSession):
        return await self.interventions_repository.get_nearest_neighbor(lat, lon, db)
    
class GetWithinRadiusUseCase:
    def __init__(self, interventions_repository: InterventionsRepository):
        self.interventions_repository = interventions_repository

    async def execute(self, lat: float, lon: float, radius: float, db: AsyncSession):
        radius_in_meters = self.convert_radius_to_meters(radius)
        return await self.interventions_repository.get_within_radius(lat, lon, radius_in_meters, db)
    
    def convert_radius_to_meters(self, radius: float) -> float:
        return radius * 1000
    
class GetWithinPolygonUseCase:
    def __init__(self, interventions_repository: InterventionsRepository):
        self.interventions_repository = interventions_repository

    async def execute(self, polygon: PolygonCoordinates, db: AsyncSession):
        polygon_wkt = self.convert_polygon_to_wkt(polygon)
        return await self.interventions_repository.get_within_polygon(polygon_wkt, db)
    
    def convert_polygon_to_wkt(self, data: PolygonCoordinates) -> str:
        wkt = Polygon(data).wkt
        return wkt
    
class CreateInterventionUseCase:
    def __init__(self, interventions_repository: InterventionsRepository):
        self.interventions_repository = interventions_repository

    async def execute(self, intervention: InterventionCreate, db: AsyncSession):
        return await self.interventions_repository.create_intervention(intervention, db)