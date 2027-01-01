from fastapi import FastAPI
from app.routers.notes import router as user_router
from app.api.v1.auth import router as auth_router
from app.db.redis import create_redis_client

from contextlib import asynccontextmanager



@asynccontextmanager
async def lifespan(app:FastAPI):
    # Application startup
    redis_client = await  create_redis_client()
    app.state.redis = redis_client
    print("Redis connectes successfully")
    yield 

    await redis_client.aclose()
    print("Redies connection closed")



app = FastAPI(
    title= "Notes API",
    version="1.0.0",
    lifespan=lifespan,
)



app.include_router(user_router)
app.include_router(auth_router)


@app.get("/health")
def health():
    return {"message":"Active"}
