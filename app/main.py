from fastapi import FastAPI
from app.database import engine
from app.models import user as user_model
from app.routers import user as user_router

app = FastAPI()

user_model.Base.metadata.create_all(bind=engine)

app.include_router(user_router.router)


@app.get("/")
def root():
    return {"msg": "CRUD Project"}
