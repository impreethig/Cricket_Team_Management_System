from sqlalchemy.orm import Session
from app.models.player import Player

def create_player(db: Session, player: Player):
    db.add(player)
    db.commit()
    db.refresh(player)
    return player


def get_all_players(db: Session):
    return db.query(Player).all()


def get_player_by_id(db: Session, player_id: int):
    return db.query(Player).filter(Player.id == player_id).first()


def update_player(db: Session, db_player: Player, data: dict):
    for key, value in data.items():
        setattr(db_player, key, value)

    db.commit()
    db.refresh(db_player)
    return db_player


def delete_player(db: Session, db_player: Player):
    db.delete(db_player)
    db.commit()