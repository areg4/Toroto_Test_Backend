from geoalchemy2 import Geometry
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import Integer, String
from app.infrastructure.orm.base import Base

class Area(Base):
    __tablename__ = "areas"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)

    area_id: Mapped[str] = mapped_column(
        String, unique=True, nullable=False
    )

    name: Mapped[str] = mapped_column(
        String, nullable=False
    )

    geom = mapped_column(
        Geometry(
            geometry_type="POLYGON",
            srid=4326,
            spatial_index=True,
        ),
        nullable=False,
    )