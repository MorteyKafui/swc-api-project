from datetime import date

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.schemas.schemas import Player
from app.services.crud import get_player, get_players


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# DBSessionDep = Annotated[Session, Depends(get_db)]

router = APIRouter(prefix="/players", tags=["Players"])


@router.get("/", response_model=list[Player])
def read_players(
    skip: int = 0,
    limit: int = 100,
    minimum_last_changed_date: date = None,
    first_name: str = None,
    last_name: str = None,
    db: Session = Depends(get_db),
):
    players = get_players(
        db,
        skip=skip,
        limit=limit,
        min_last_changed_date=minimum_last_changed_date,
        first_name=first_name,
        last_name=last_name,
    )

    return players


@router.get("/{player_id}", response_model=Player)
def read_player(player_id: int, db: Session = Depends(get_db)):
    player = get_player(db, player_id=player_id)
    if player is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Player not found")
    return player
