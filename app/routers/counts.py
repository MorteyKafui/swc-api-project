from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.routers.players import get_db
from app.schemas.schemas import Counts
from app.services.crud import get_league_count, get_player_count, get_team_count

router = APIRouter(prefix="/counts", tags=["Analytics"])


@router.get("/", response_model=Counts)
def get_count(db: Session = Depends(get_db)):
    counts = Counts(league_count=get_league_count(db), team_count=get_team_count(db), player_count=get_player_count(db))
    return counts
