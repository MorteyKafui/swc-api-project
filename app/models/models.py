from datetime import date

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class Player(Base):
    __tablename__ = "player"

    player_id: Mapped[int] = mapped_column(primary_key=True, index=True)
    gsis_id: Mapped[str] = mapped_column(nullable=True)
    first_name: Mapped[str]
    last_name: Mapped[str]
    position: Mapped[str]
    last_changed_date: Mapped[date]

    performances: Mapped[list["Performace"]] = relationship("Performace", back_populates="player")
    teams: Mapped[list["Team"]] = relationship("Team", secondary="team_player", back_populates="players")


class Performace(Base):
    __tablename__ = "performance"

    performance_id: Mapped[int] = mapped_column(primary_key=True, index=True)
    week_number: Mapped[str]
    fantasy_points: Mapped[float]
    last_changed_date: Mapped[date]

    player_id: Mapped[int] = mapped_column(ForeignKey("player.player_id"))
    player: Mapped["Player"] = relationship("Player", back_populates="performances")


class League(Base):
    __tablename__ = "league"

    league_id: Mapped[int] = mapped_column(primary_key=True, index=True)
    league_name: Mapped[str]
    scoring_type: Mapped[str]
    last_changed_date: Mapped[date]

    teams: Mapped[list["Team"]] = relationship("Team", back_populates="league")


class Team(Base):
    __tablename__ = "team"

    team_id: Mapped[int] = mapped_column(primary_key=True, index=True)
    team_name: Mapped[str]
    last_changed_date: Mapped[date]

    league_id: Mapped[int] = mapped_column(ForeignKey("league.league_id"))
    league: Mapped["League"] = relationship("League", back_populates="teams")
    players: Mapped[list["Player"]] = relationship("Player", secondary="team_player", back_populates="teams")


class TeamPlayer(Base):
    __tablename__ = "team_player"

    team_id: Mapped[int] = mapped_column(ForeignKey("team.team_id"), primary_key=True, index=True)
    player_id: Mapped[int] = mapped_column(ForeignKey("player.player_id"), primary_key=True, index=True)
    last_changed_date: Mapped[date]
