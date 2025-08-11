from datetime import date

from fastapi import APIRouter, Depends, HTTPException, Query, status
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

router = APIRouter(prefix="/players", tags=["Player"])


@router.get("/", response_model=list[Player])
def read_players(
    skip: int = Query(0, description="The number of items to skip at the beginning of API call."),
    limit: int = Query(100, description="The number of records to return after the skipped records."),
    minimum_last_changed_date: date = Query(
        None,
        description="The minimum date of change that you want to return records. Exclude any records changed before this.",
    ),
    first_name: str = Query(None, description="The first name of the players to return"),
    last_name: str = Query(None, description="The last name of the players to return"),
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


@router.get(
    "/{player_id}",
    response_model=Player,
    summary="Get one player using the Player ID, which is internal to SWC",
    description="If you have an SWC Player ID of a player from another API call such as v0_get_players, you can call this API using the player ID",
    response_description="One NFL player",
    operation_id="v0_get_players_by_player_id",
)
def read_player(player_id: int, db: Session = Depends(get_db)):
    player = get_player(db, player_id=player_id)
    if player is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Player not found")
    return player
