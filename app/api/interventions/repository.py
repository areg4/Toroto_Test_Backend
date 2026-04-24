from typing import Protocol

from geoalchemy2 import WKTElement
from app.api.interventions.entity import Intervention
from app.api.interventions.schemas import InterventionCreate, InterventionUpdate

class InterventionsRepository(Protocol):
    # Query
    async def get_interventions(self, db) -> list[Intervention]:
        ...

    # Query
    # TODO: Implement get_intervention in the repository and use it in the use case and route
    async def get_intervention(self, intervention_id: str, db) -> Intervention:
        ...

    # Query
    async def get_nearest_neighbor(self, lat: float, lon: float, db) -> Intervention:
        ...

    # Query
    async def get_within_radius(self, lat: float, lon: float, radius: float, db) -> list[Intervention]:
        ...

    # Query
    async def get_within_polygon(self, polygon: str, db) -> list[Intervention]:
        ...


    # Command
    # TODO: Implement create_intervention in the repository and use it in the use case and route
    async def create_intervention(self, intervention: InterventionCreate, db) -> Intervention:
        ...

    # Command
    # TODO: Implement update_intervention in the repository and use it in the use case and route
    async def update_intervention(self, intervention_id: str, intervention: InterventionUpdate, db) -> Intervention:
        ...

    # Command
    # TODO: Implement delete_intervention in the repository and use it in the use case and route
    async def delete_intervention(self, intervention_id: str, db) -> None:
        ...