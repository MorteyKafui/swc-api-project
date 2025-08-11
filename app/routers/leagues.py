from datetime import date

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.routers.players import get_db
from app.schemas.schemas import League
from app.services.crud import get_league, get_leagues

router = APIRouter(prefix="/leagues", tags=["Membership"])


@router.get("/{league_id}", response_model=League)
def read_league(league_id: int, db: Session = Depends(get_db)):
    league = get_league(db, league_id=league_id)
    if league is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="League not found")
    return league


@router.get("/v0/leagues/", response_model=list[League])
def read_leagues(
    skip: int = 0,
    limit: int = 100,
    minimum_last_changed_date: date = None,
    league_name: str = None,
    db: Session = Depends(get_db),
):
    leagues = get_leagues(
        db, skip=skip, limit=limit, min_last_changed_date=minimum_last_changed_date, league_name=league_name
    )
    return leagues
