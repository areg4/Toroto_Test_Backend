from pydantic import BaseModel
from typing import Any, List, Optional

PolygonCoordinates = List[List[float]]


class PolygonGeometry(BaseModel):
    type: str
    coordinates: List[PolygonCoordinates]


class AreaCreate(BaseModel):
    area_id: str
    name: str
    geometry: PolygonGeometry


class AreaResponse(BaseModel):
    area_id: str
    name: str
    geometry: PolygonGeometry


class AreaUpdate(BaseModel):
    name: str
    geometry: PolygonGeometry

class ResponseData(BaseModel):
    success: bool
    data: Optional[Any] = [] or {}
    error: Optional[str] = None