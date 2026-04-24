from pydantic import BaseModel
from typing import Any, List, Optional

PolygonCoordinates = List[List[float]]

class NaturalLanguageQueryRequest(BaseModel):
    query: str
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    radius_km: Optional[float] = None
    coordinates: Optional[PolygonCoordinates] = None


class ParsedNLQueryResponse(BaseModel):
    action: str
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    radius_km: Optional[float] = None
    coordinates: Optional[PolygonCoordinates] = None
    start_date: Optional[str] = None
    end_date: Optional[str] = None

class ResponseData(BaseModel):
    success: bool
    data: Optional[Any] = [] or {}
    error: Optional[str] = None