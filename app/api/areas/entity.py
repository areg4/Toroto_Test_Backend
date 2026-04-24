from dataclasses import dataclass
from typing import List

PolygonCoordinates = List[List[float]]

@dataclass(frozen=True)
class Geometry:
    type: str
    coordinates: List[PolygonCoordinates]

@dataclass
class Area:
    area_id: str
    name: str
    geometry: Geometry