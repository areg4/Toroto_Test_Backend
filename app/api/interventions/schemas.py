from pydantic import BaseModel
from datetime import date, datetime
from typing import Any, Dict, List, Optional

class Coordinates(BaseModel):
    lat: float
    lon: float

class InterventionCreate(BaseModel):
    type: str
    subtype: str
    status: str
    project_id: str
    region: str
    coordinates: Coordinates
    date: date
    timestamp: datetime
    operator_id: str
    priority: str
    source: str
    quality_score: float
    metadata: Dict
    metrics: Dict


class InterventionResponse(BaseModel):
    id: str
    type: str
    subtype: str
    status: str
    project_id: str
    region: str
    coordinates: Coordinates
    date: date
    timestamp: datetime
    operator_id: str
    priority: str
    source: str
    quality_score: float
    metadata: Dict
    metrics: Dict

class InterventionUpdate(BaseModel):
    type: str
    subtype: str
    status: str
    project_id: str
    region: str
    coordinates: Coordinates
    date: date
    timestamp: datetime
    operator_id: str
    priority: str
    source: str
    quality_score: float
    metadata: Dict
    metrics: Dict


class ResponseData(BaseModel):
    success: bool
    data: Optional[Any] = [] or {}
    error: Optional[str] = None