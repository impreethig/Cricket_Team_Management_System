from pydantic import BaseModel, Field

class PlayerBase(BaseModel):
    name: str = Field(..., min_length=2)
    jersey_number: int
    role: str
    total_matches: int = 0
    team_name: str
    country: str
    description: str | None = None


class PlayerCreate(PlayerBase):
    pass


class PlayerUpdate(PlayerBase):
    pass


class PlayerResponse(PlayerBase):
    id: int

    class Config:
        from_attributes = True