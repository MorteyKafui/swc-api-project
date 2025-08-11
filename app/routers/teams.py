from datetime import date

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.routers.players import get_db
from app.schemas.schemas import Team
from app.services.crud import get_teams

router = APIRouter(prefix="/teams", tags=["Membership"])


@router.get("/v0/teams/", response_model=list[Team])
def read_teams(
    skip: int = 0,
    limit: int = 100,
    minimum_last_changed_date: date = None,
    team_name: str = None,
    league_id: int = None,
    db: Session = Depends(get_db),
):
    teams = get_teams(
        db,
        skip=skip,
        limit=limit,
        min_last_changed_date=minimum_last_changed_date,
        team_name=team_name,
        league_id=league_id,
    )
    return teams
