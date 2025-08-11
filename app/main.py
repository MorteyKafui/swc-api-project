from fastapi import FastAPI
from scalar_fastapi import get_scalar_api_reference

from app.routers.counts import router as counts_router
from app.routers.leagues import router as leagues_router
from app.routers.performances import router as performances_player
from app.routers.players import router as players_router
from app.routers.teams import router as teams_router

app = FastAPI()


# def get_db():
#     db = SessionLocal()
#     try:
#         yield db
#     finally:
#         db.close()


# DBSessionDep = Annotated[Session, Depends(get_db)]

app.include_router(players_router, prefix="/api/v1")
app.include_router(performances_player, prefix="/api/v1")
app.include_router(leagues_router, prefix="/api/v1")
app.include_router(teams_router, prefix="/api/v1")
app.include_router(counts_router, prefix="/api/v1")


@app.get("/", include_in_schema=False)
async def root():
    return {"message": "API very healthy"}


@app.get("/scalar", include_in_schema=False)
async def scalar_html():
    return get_scalar_api_reference(
        openapi_url=app.openapi_url,
        title=app.title,
    )
