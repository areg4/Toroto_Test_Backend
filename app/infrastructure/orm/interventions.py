from sqlalchemy.orm import DeclarativeBase, Mapped, column_property, mapped_column
from sqlalchemy import String, Float, JSON, Date, DateTime, func, text
from geoalchemy2 import Geography
from app.infrastructure.orm.base import Base

class Intervention(Base):
    __tablename__ = "interventions"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    external_id: Mapped[str] = mapped_column(String, unique=True)
    type_: Mapped[str] = mapped_column("type", String)
    subtype: Mapped[str] = mapped_column(String)
    status: Mapped[str] = mapped_column(String)
    project_id: Mapped[str] = mapped_column(String)
    region: Mapped[str] = mapped_column(String)

    geom = mapped_column(Geography(geometry_type='POINT', srid=4326))

    geom_geojson = column_property(
        func.ST_AsGeoJSON(geom, maxdecimaldigits=6)
    )

    date: Mapped[Date] = mapped_column(Date)
    timestamp: Mapped[DateTime] = mapped_column(DateTime)

    operator_id: Mapped[str] = mapped_column(String)
    priority: Mapped[str] = mapped_column(String)
    source: Mapped[str] = mapped_column(String)
    quality_score: Mapped[float] = mapped_column(Float)

    metadata_: Mapped[dict] = mapped_column("metadata", JSON)
    metrics: Mapped[dict] = mapped_column(JSON)