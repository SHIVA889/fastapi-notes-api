from fastapi import FastAPI
from app.routers.notes import router as user_router
from app.api.v1.auth import router as auth_router


app = FastAPI(
    title="Notes API ",
    version="1.0.0",
)

app.include_router(user_router)
app.include_router(auth_router)

@app.get("/health")
def health():
    return {"message":"Active"}