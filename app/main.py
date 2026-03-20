from fastapi import FastAPI
from app.database import Base, engine
from app.routes import player_routes

app = FastAPI(title="Cricket Team API")

Base.metadata.create_all(bind=engine)

app.include_router(player_routes.router)

@app.get("/")
def home():
    return {"message": "API Running"}