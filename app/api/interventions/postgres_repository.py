from sqlalchemy import func, select
import json
import datetime
from app.api.interventions.exceptions import DuplicateInterventionError, InterventionNotFound
from app.infrastructure.orm.interventions import Intervention as InterventionModel
from app.api.interventions.repository import InterventionsRepository
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from app.api.interventions.schemas import Coordinates, InterventionResponse
from geoalchemy2.functions import ST_AsGeoJSON, ST_Intersects
from app.api.interventions.exceptions import DuplicateInterventionError, ForeignKeyInterventionError, InterventionNotFound
from app.api.interventions.entity import Intervention

class InterventionsPostgresRepository(InterventionsRepository):
    # Query
    async def get_interventions(self, db: AsyncSession):
        try:
            stmt = select(
                InterventionModel.external_id,
                InterventionModel.type_,
                InterventionModel.subtype,
                InterventionModel.status,
                InterventionModel.project_id,
                InterventionModel.region,
                ST_AsGeoJSON(InterventionModel.geom).label("geom"),
                InterventionModel.date,
                InterventionModel.timestamp,
                InterventionModel.operator_id,
                InterventionModel.priority,
                InterventionModel.source,
                InterventionModel.quality_score,
                InterventionModel.metadata_,
                InterventionModel.metrics,
            )
            result = await db.execute(stmt)
            interventions = result.all()
            if not interventions:
                raise InterventionNotFound()  
            return [
                InterventionResponse(
                    id=i.external_id,
                    type=i.type_,
                    subtype=i.subtype,
                    status=i.status,
                    project_id=i.project_id,
                    region=i.region,
                    coordinates=Coordinates(lat=json.loads(i.geom)["coordinates"][1], lon=json.loads(i.geom)["coordinates"][0]),
                    date=i.date,
                    timestamp=i.timestamp,
                    operator_id=i.operator_id,
                    priority=i.priority,
                    source=i.source,
                    quality_score=i.quality_score,
                    metadata=i.metadata_,
                    metrics=i.metrics
                )
                for i in interventions
            ]
        except InterventionNotFound as e:
            raise e
        except SQLAlchemyError as e:
            raise RuntimeError(f"Error obtaining the interventions: {str(e)}") from e
        except Exception as e:
            raise RuntimeError(f"Error obtaining the interventions: {str(e)}") from e
    
    # Query
    async def get_nearest_neighbor(self, lat, lon, db):
        try:
            stmt = select(
                InterventionModel.external_id,
                InterventionModel.type_,
                InterventionModel.subtype,
                InterventionModel.status,
                InterventionModel.project_id,
                InterventionModel.region,
                ST_AsGeoJSON(InterventionModel.geom).label("geom"),
                InterventionModel.date,
                InterventionModel.timestamp,
                InterventionModel.operator_id,
                InterventionModel.priority,
                InterventionModel.source,
                InterventionModel.quality_score,
                InterventionModel.metadata_,
                InterventionModel.metrics,
            ).order_by(InterventionModel.geom.distance_centroid(f'SRID=4326;POINT({lon} {lat})')).limit(1)
            result = await db.execute(stmt)
            intervention = result.first()
            if not intervention:
                return None
            return InterventionResponse(
                    id=intervention.external_id,
                    type=intervention.type_,
                    subtype=intervention.subtype,
                    status=intervention.status,
                    project_id=intervention.project_id,
                    region=intervention.region,
                    coordinates=Coordinates(lat=json.loads(intervention.geom)["coordinates"][1], lon=json.loads(intervention.geom)["coordinates"][0]),
                    date=intervention.date,
                    timestamp=intervention.timestamp,
                    operator_id=intervention.operator_id,
                    priority=intervention.priority,
                    source=intervention.source,
                    quality_score=intervention.quality_score,
                    metadata=intervention.metadata_,
                    metrics=intervention.metrics
                )
        except SQLAlchemyError as e:
            raise RuntimeError(f"Error in obtaining the nearest intervention: {str(e)}")
        except Exception as e:
            raise RuntimeError(f"Error in obtaining the nearest intervention: {str(e)}") from e
    
    # Query
    async def get_within_radius(self, lat, lon, radius, db):
        try:
            stmt = select(
                InterventionModel.external_id,
                InterventionModel.type_,
                InterventionModel.subtype,
                InterventionModel.status,
                InterventionModel.project_id,
                InterventionModel.region,
                ST_AsGeoJSON(InterventionModel.geom).label("geom"),
                InterventionModel.date,
                InterventionModel.timestamp,
                InterventionModel.operator_id,
                InterventionModel.priority,
                InterventionModel.source,
                InterventionModel.quality_score,
                InterventionModel.metadata_,
                InterventionModel.metrics,
            ).where(InterventionModel.geom.distance_centroid(f'SRID=4326;POINT({lon} {lat})') <= radius)
            result = await db.execute(stmt)
            interventions = result.all()     
            if not interventions:
                return []
            return [
                InterventionResponse(
                    id=i.external_id,
                    type=i.type_,
                    subtype=i.subtype,
                    status=i.status,
                    project_id=i.project_id,
                    region=i.region,
                    coordinates=Coordinates(lat=json.loads(i.geom)["coordinates"][1], lon=json.loads(i.geom)["coordinates"][0]),
                    date=i.date,
                    timestamp=i.timestamp,
                    operator_id=i.operator_id,
                    priority=i.priority,
                    source=i.source,
                    quality_score=i.quality_score,
                    metadata=i.metadata_,
                    metrics=i.metrics
                )
                for i in interventions
            ]
        except SQLAlchemyError as e:
            raise RuntimeError(f"Error obtaining interventions within the radius: {str(e)}") from e
        except Exception as e:
            raise RuntimeError(f"Error obtaining interventions within the radius: {str(e)}") from e
    
    # Query
    async def get_within_polygon(self, polygon_wkt: str, db: AsyncSession):
        try:
            stmt = select(
                InterventionModel.external_id,
                InterventionModel.type_,
                InterventionModel.subtype,
                InterventionModel.status,
                InterventionModel.project_id,
                InterventionModel.region,
                ST_AsGeoJSON(InterventionModel.geom).label("geom"),
                InterventionModel.date,
                InterventionModel.timestamp,
                InterventionModel.operator_id,
                InterventionModel.priority,
                InterventionModel.source,
                InterventionModel.quality_score,
                InterventionModel.metadata_,
                InterventionModel.metrics,
            ).where(ST_Intersects(InterventionModel.geom, func.ST_GeomFromText(polygon_wkt, 4326)))
            result = await db.execute(stmt)
            interventions = result.all()
            if not interventions:
                return []
            return [
                InterventionResponse(
                    id=i.external_id,
                    type=i.type_,
                    subtype=i.subtype,
                    status=i.status,
                    project_id=i.project_id,
                    region=i.region,
                    coordinates=Coordinates(lat=json.loads(i.geom)["coordinates"][1], lon=json.loads(i.geom)["coordinates"][0]),
                    date=i.date,
                    timestamp=i.timestamp,
                    operator_id=i.operator_id,
                    priority=i.priority,
                    source=i.source,
                    quality_score=i.quality_score,
                    metadata=i.metadata_,
                    metrics=i.metrics
                )
                for i in interventions
            ]
        except SQLAlchemyError as e:
            raise RuntimeError(f"Error obtaining interventions within the polygon: {str(e)}") from e
        except Exception as e:
            raise RuntimeError(f"Error obtaining interventions within the polygon: {str(e)}") from e
        
    async def create_intervention(self, intervention: Intervention, db: AsyncSession):
        try:
            next_id = await self._get_next_external_id(db)
            new_intervention = InterventionModel(
                external_id=next_id,
                type_=intervention.type,
                subtype=intervention.subtype,
                status=intervention.status,
                project_id=intervention.project_id,
                region=intervention.region,
                geom=func.ST_SetSRID(func.ST_MakePoint(intervention.coordinates.lon, intervention.coordinates.lat), 4326),
                date=datetime.date.fromisoformat(str(intervention.date)),
                timestamp=datetime.datetime.fromisoformat(str(intervention.timestamp).replace('Z', '+00:00')).replace(tzinfo=None),
                operator_id=intervention.operator_id,
                priority=intervention.priority,
                source=intervention.source,
                quality_score=intervention.quality_score,
                metadata_=intervention.metadata,
                metrics=intervention.metrics
            )
            db.add(new_intervention)
            await db.commit()
            await db.refresh(new_intervention, attribute_names=["geom_geojson"])
            return InterventionResponse(
                    id=new_intervention.external_id,
                    type=new_intervention.type_,
                    subtype=new_intervention.subtype,
                    status=new_intervention.status,
                    project_id=new_intervention.project_id,
                    region=new_intervention.region,
                    coordinates=Coordinates(lat=json.loads(new_intervention.geom_geojson)["coordinates"][1], lon=json.loads(new_intervention.geom_geojson)["coordinates"][0]),
                    date=new_intervention.date,
                    timestamp=new_intervention.timestamp,
                    operator_id=new_intervention.operator_id,
                    priority=new_intervention.priority,
                    source=new_intervention.source,
                    quality_score=new_intervention.quality_score,
                    metadata=new_intervention.metadata_,
                    metrics=new_intervention.metrics
                )
        except IntegrityError as e:
            await db.rollback()
            if "unique" in str(e.orig).lower() or "duplicate" in str(e.orig).lower():
                raise DuplicateInterventionError() from e
            if "foreign key" in str(e.orig).lower():
                raise ForeignKeyInterventionError() from e
            raise
        except SQLAlchemyError as e:
            await db.rollback()
            raise RuntimeError(f"Error creating the intervention: {str(e)}") from e
        except Exception as e:
            await db.rollback()
            raise RuntimeError(f"Error creating the intervention: {str(e)}") from e 
        
    async def _get_next_external_id(self, db: AsyncSession) -> str:
        stmt = select(InterventionModel.external_id).order_by(InterventionModel.id.desc()).limit(1)
        result = await db.execute(stmt)
        row = result.fetchone()
        
        if row is None:
            return "int_001"
        
        last_id = row.external_id
        number = int(last_id.split("_")[1])
        return f"int_{number + 1:03d}"