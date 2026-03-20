from sqlalchemy import Column, Integer, String
from app.database import Base

class Player(Base):
    __tablename__ = "players"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    jersey_number = Column(Integer, nullable=False)
    role = Column(String, nullable=False)
    total_matches = Column(Integer, default=0)
    team_name = Column(String)
    country = Column(String)
    description = Column(String)