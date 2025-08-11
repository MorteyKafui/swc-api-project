from datetime import date

from sqlalchemy.orm import Session, joinedload

from app.models.models import League, Performace, Player, Team


def get_player(db: Session, player_id: int):
    return db.query(Player).filter(Player.player_id == player_id).first()


def get_players(
    db: Session,
    skip: int = 0,
    limit: int = 100,
    min_last_changed_date: date = None,
    last_name: str = None,
    first_name: str = None,
):
    query = db.query(Player)

    if min_last_changed_date:
        query = query.filter(Player.last_changed_date >= min_last_changed_date)

    if first_name:
        query = query.filter(Player.first_name == first_name)

    if last_name:
        query = query.filter(Player.last_name == last_name)

    return query.offset(skip).limit(limit).all()


def get_performances(db: Session, skip: int = 0, limit: int = 100, min_last_changed_date: date = None):
    query = db.query(Performace)

    if min_last_changed_date:
        query = query.filter(Performace.last_changed_date >= min_last_changed_date)

    return query.offset(skip).limit(limit).all()


def get_league(db: Session, league_id: int = None):
    return db.query(League).filter(League.league_id == league_id).first()


def get_leagues(
    db: Session, skip: int = 0, limit: int = 100, min_last_changed_date: date = None, league_name: str = None
):
    query = db.query(League).options(joinedload(League.teams))
    if min_last_changed_date:
        query = query.filter(League.last_changed_date >= min_last_changed_date)

    if league_name:
        query = query.filter(League.league_name == league_name)

    return query.offset(skip).limit(limit).all()


def get_teams(
    db: Session,
    skip: int = 0,
    limit: int = 100,
    min_last_changed_date: date = None,
    team_name: str = None,
    league_id: int = None,
):
    query = db.query(Team)
    if min_last_changed_date:
        query = query.filter(Team.last_changed_date >= min_last_changed_date)

    if team_name:
        query = query.filter(Team.team_name == team_name)

    if league_id:
        query = query.filter(Team.league_id == league_id)

    return query.offset(skip).limit(limit).all()


def get_player_count(db: Session):
    query = db.query(Player)
    return query.count()


def get_team_count(db: Session):
    query = db.query(Team)
    return query.count()


def get_league_count(db: Session):
    query = db.query(League)
    return query.count()
