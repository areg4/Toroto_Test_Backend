from dataclasses import dataclass

@dataclass
class Coordinates:
    lat: float
    lon: float

@dataclass
class Metadata:
    photos_count: int
    notes_count: int
    offline_captured: bool

@dataclass
class Metrics:
    area_m2: int
    length_m: int
    estimated_benefit_score: float

@dataclass
class Intervention:
    external_id: str
    type: str
    subtype: str
    status: str
    project_id: str
    region: str
    coordinates: Coordinates
    date: str
    timestamp: str
    operator_id: str
    priority: str
    source: str
    quality_score: float
    metadata: Metadata
    metrics: Metrics