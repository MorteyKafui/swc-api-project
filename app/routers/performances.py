from datetime import date

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.routers.players import get_db
from app.schemas.schemas import Performance
from app.services.crud import get_performances

router = APIRouter(prefix="/performances", tags=["Performances"])


@router.get("/", response_model=list[Performance])
def read_performances(
    skip: int = 0, limit: int = 100, minimum_last_changed_date: date = None, db: Session = Depends(get_db)
):
    performances = get_performances(db, skip=skip, limit=limit, min_last_changed_date=minimum_last_changed_date)
    return performances
