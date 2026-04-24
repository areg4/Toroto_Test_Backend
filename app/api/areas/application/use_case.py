from app.api.areas.repository import AreasRepository
from sqlalchemy.ext.asyncio import AsyncSession


class GetAllAreasUseCase:
    def __init__(self, area_repository: AreasRepository):
        self.area_repository = area_repository

    async def execute(self, db: AsyncSession):
        return await self.area_repository.get_areas(db)
    
class CreateAreaUseCase:
    def __init__(self, area_repository: AreasRepository):
        self.area_repository = area_repository

    async def execute(self, area, db: AsyncSession):
        return await self.area_repository.create_area(area, db)