from sqlalchemy.orm import DeclarativeBase
from sqlalchemy import ForeignKey, String, DateTime, Float, UniqueConstraint, Time
from datetime import datetime, timezone, time
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from sqlalchemy.orm import relationship


class Base(DeclarativeBase):
    pass


class VeterinaryPractice(Base):
    __tablename__ = 'veterinary_practice'

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    street: Mapped[str] = mapped_column(String(255), nullable=False)
    house_number: Mapped[str] = mapped_column(String(20), nullable=False)
    postal_code: Mapped[str] = mapped_column(String(5), nullable=False)
    city: Mapped[str] = mapped_column(String(255), nullable=False)
    latitude: Mapped[float] = mapped_column(Float, nullable=False)
    longitude: Mapped[float] = mapped_column(Float, nullable=False)
    phone: Mapped[str] = mapped_column(String(255), nullable=False)
    emergency_phone: Mapped[str | None] = mapped_column(String(255))
    email: Mapped[str | None] = mapped_column(String(255))
    website: Mapped[str | None] = mapped_column(String(255))
    opening_hours: Mapped[list["OpeningHours"]] = relationship(back_populates="practice")
    favorites: Mapped[list["Favorite"]] = relationship(back_populates="practice")
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False
    )
    last_verified_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True
    )


class OpeningHours(Base):
    __tablename__ = 'opening_hours'

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    practice_id: Mapped[int] = mapped_column(ForeignKey(
        "veterinary_practice.id"),
        nullable=False
    )
    practice: Mapped["VeterinaryPractice"] = relationship(
        back_populates="opening_hours"
    )
    weekday: Mapped[int] = mapped_column(nullable=False)
    opens_at: Mapped[time] = mapped_column(Time, nullable=False)
    closes_at: Mapped[time] = mapped_column(Time, nullable=False)


class Species(Base):
    __tablename__ = 'species'

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(255), unique=True, nullable=False)


class PracticeSpecies(Base):
    __tablename__ = 'practice_species'
    __table_args__ = (
        UniqueConstraint("practice_id", "species_id"),
    )

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    practice_id: Mapped[int] = mapped_column(ForeignKey(
        "veterinary_practice.id"),
        nullable=False
    )
    species_id: Mapped[int] = mapped_column(ForeignKey("species.id"), nullable=False)


class EmergencyDuty(Base):
    __tablename__ = 'emergency_duty'

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    practice_id: Mapped[int] = mapped_column(ForeignKey(
        "veterinary_practice.id"),
        nullable=False
    )
    valid_from: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True
    )
    valid_until: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True
    )
    source: Mapped[str] = mapped_column(String(255))
    last_verified_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True
    )
    verification_status: Mapped[str] = mapped_column(String(255), nullable=False)


class User(Base):
    __tablename__ = 'users'

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    email: Mapped[str] = mapped_column(String(255), unique=True, nullable=False)
    hashed_password: Mapped[str] = mapped_column(String(255), nullable=False)
    favorites: Mapped[list["Favorite"]] = relationship(back_populates="user")
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False
    )


class Favorite(Base):
    __tablename__ = 'favorite'
    __table_args__ = (
        UniqueConstraint("user_id", "practice_id"),
    )

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)
    practice_id: Mapped[int] = mapped_column(
        ForeignKey("veterinary_practice.id"),
        nullable=False
    )
    user: Mapped["User"] = relationship("User", back_populates="favorites")
    practice: Mapped["VeterinaryPractice"] = relationship(
        "VeterinaryPractice",
        back_populates="favorites"
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False
    )
