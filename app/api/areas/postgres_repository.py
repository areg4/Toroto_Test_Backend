import json
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from app.api.areas.entity import Area
from app.api.areas.exceptions import AreaNotFound, DuplicateAreaError, ForeignKeyAreaError
from app.api.areas.repository import AreasRepository
from app.api.areas.schemas import AreaResponse
from app.infrastructure.orm.areas import Area as AreaModel
from geoalchemy2.functions import ST_AsGeoJSON
from geoalchemy2.shape import from_shape
from shapely.geometry import Polygon

class AreasPostgresRepository(AreasRepository):

    # Command
    async def create_area(self, area: Area, db: AsyncSession):
        try:
            poly = Polygon(area.geometry.coordinates[0])
            new_area = AreaModel(area_id=area.area_id, name=area.name, geom=from_shape(poly, srid=4326))
            db.add(new_area)
            await db.commit()
            await db.refresh(new_area)
            return AreaResponse(area_id=new_area.area_id, name=new_area.name, geometry=json.loads(json.dumps(poly.__geo_interface__)))
        except IntegrityError as e:
            await db.rollback()
            if "unique" in str(e.orig).lower() or "duplicate" in str(e.orig).lower():
                raise DuplicateAreaError() from e
            if "foreign key" in str(e.orig).lower():
                raise ForeignKeyAreaError() from e
            raise
        except SQLAlchemyError as e:
            await db.rollback()
            raise RuntimeError(f"Error creating the area: {str(e)}") from e
        except Exception as e:
            await db.rollback()
            raise RuntimeError(f"Error creating the area: {str(e)}") from e
            
    # Query
    async def get_areas(self, db: AsyncSession):
        try:
            stmt = select(
                AreaModel.id,
                AreaModel.area_id,
                AreaModel.name,
                ST_AsGeoJSON(AreaModel.geom).label("geom")
            )
            result = await db.execute(stmt)
            areas = result.all()
            if not areas:
                raise AreaNotFound()
            return [
                AreaResponse(
                    area_id=a.area_id,
                    name=a.name,
                    geometry=json.loads(a.geom)
                )
                for a in areas
            ]
        except AreaNotFound as e:
            raise e
        except SQLAlchemyError as e:
            raise RuntimeError(f"Error obtaining the areas: {str(e)}") from e
        except Exception as e:
            raise RuntimeError(f"Error obtaining the areas: {str(e)}") from e