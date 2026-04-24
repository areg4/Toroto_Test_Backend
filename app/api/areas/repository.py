from typing import List, Protocol

from app.api.areas.entity import Area
from app.api.areas.schemas import AreaCreate, AreaUpdate


class AreasRepository(Protocol):
    async def get_areas(self) -> List[Area]:
        ...

    async def get_area(self, area_id: str) -> Area:
        ...

    async def create_area(self, area: AreaCreate) -> Area:
        ...

    async def update_area(self, area_id: str, area: AreaUpdate) -> Area:
        ...

    async def delete_area(self, area_id: str) -> None:
        ...