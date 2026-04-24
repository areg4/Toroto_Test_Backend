import json
import asyncio
import datetime

from sqlalchemy import text
from database import AsyncSessionLocal
from sqlalchemy.ext.asyncio import AsyncSession

async def load_data_from_json(file_path: str, db: AsyncSession):
    with open(file_path, 'r') as f:
        data = json.load(f)

    has_records = await db.execute(text("""SELECT EXISTS (SELECT 1 FROM interventions);"""))

    if not has_records:
        for intervention in data["interventions"]:
            params = {
                "external_id": intervention["id"],
                "type": intervention["type"],
                "subtype": intervention["subtype"],
                "status": intervention["status"],
                "project_id": intervention["project_id"],
                "region": intervention["region"],
                "lon": intervention["coordinates"]["lon"],
                "lat": intervention["coordinates"]["lat"],
                "date": datetime.date.fromisoformat(intervention["date"]),
                "timestamp": datetime.datetime.fromisoformat(intervention["timestamp"].replace('Z', '+00:00')).replace(tzinfo=None),
                "operator_id": intervention["operator_id"],
                "priority": intervention["priority"],
                "source": intervention["source"],
                "quality_score": intervention["quality_score"],
                "metadata": json.dumps(intervention["metadata"]),
                "metrics": json.dumps(intervention["metrics"])
            }
            await db.execute(
                text("""INSERT INTO interventions (external_id, type, subtype, status, project_id, region, geom, date, timestamp, operator_id, priority, source, quality_score, metadata, metrics) values (:external_id, :type, :subtype, :status, :project_id, :region, ST_SetSRID(ST_MakePoint(:lon, :lat), 4326), :date, :timestamp, :operator_id, :priority, :source, :quality_score, :metadata, :metrics)"""), params
            )
            print(intervention)
            await db.commit()

    has_records = await db.execute(text("""SELECT EXISTS (SELECT 1 FROM areas);"""))

    if not has_records:
        for area in data["areas"]:
            params = {
                "area_id": area["area_id"],
                "name": area["name"],
                "geom": json.dumps(area["geometry"])
            }
            await db.execute(
                text("""INSERT INTO areas (area_id, name, geom) values (:area_id, :name, ST_SetSRID(ST_GeomFromGeoJSON(:geom), 4326))"""), params
            )
            print(area)
            await db.commit()

async def main():
    async with AsyncSessionLocal() as db:
        await load_data_from_json("geospatial_interventions_dataset.json", db)

asyncio.run(main())