from fastapi import HTTPException
from app.repository import player_repo
from app.models.player import Player

def create_player(db, player_data):
    player = Player(**player_data.dict())
    return player_repo.create_player(db, player)


def get_players(db):
    return player_repo.get_all_players(db)


def get_player(db, player_id):
    player = player_repo.get_player_by_id(db, player_id)
    if not player:
        raise HTTPException(status_code=404, detail="Player not found")
    return player


def update_player(db, player_id, player_data):
    player = get_player(db, player_id)
    return player_repo.update_player(db, player, player_data.dict())


def delete_player(db, player_id):
    player = get_player(db, player_id)
    player_repo.delete_player(db, player)