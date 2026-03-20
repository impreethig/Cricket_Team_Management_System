from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.schemas.player import PlayerCreate, PlayerUpdate
from app.services import player_service

router = APIRouter(prefix="/api/players", tags=["Players"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/")
def create_player(player: PlayerCreate, db: Session = Depends(get_db)):
    return player_service.create_player(db, player)


@router.get("/")
def get_players(db: Session = Depends(get_db)):
    return player_service.get_players(db)


@router.get("/{player_id}")
def get_player(player_id: int, db: Session = Depends(get_db)):
    return player_service.get_player(db, player_id)


@router.put("/{player_id}")
def update_player(player_id: int, player: PlayerUpdate, db: Session = Depends(get_db)):
    return player_service.update_player(db, player_id, player)


@router.delete("/{player_id}")
def delete_player(player_id: int, db: Session = Depends(get_db)):
    player_service.delete_player(db, player_id)
    return {"message": "Player deleted successfully"}