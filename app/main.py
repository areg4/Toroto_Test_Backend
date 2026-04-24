from fastapi import FastAPI, Depends
from app.database import get_db, ping_db
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi.middleware.cors import CORSMiddleware
from app.api.areas.routes import router as areas_router
from app.api.interventions.routes import router as interventions_router
from app.api.nlqueries.routes import router as nl_queries_router

app = FastAPI()

# CORS CONFIG
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(
    prefix="/api/v1",
    router=areas_router
)
app.include_router(
    prefix="/api/v1",
    router=interventions_router
)
app.include_router(
    prefix="/api/v1",
    router=nl_queries_router
)

@app.get("/ping")
async def ping(db: AsyncSession = Depends(get_db)):
    result = await ping_db(db)
    return  {"message": "pong", "db_result": result}