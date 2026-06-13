from sqlalchemy import Column, ForeignKey, Integer, String, UniqueConstraint
from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    pass


class OwnerModel(Base):
    __tablename__ = "owners"

    id = Column(Integer, primary_key=True)


class VehicleModel(Base):
    __tablename__ = "vehicles"

    id = Column(Integer, primary_key=True)
    owner_id = Column(Integer, ForeignKey("owners.id"), nullable=False)
    name = Column(String(100), nullable=False)
    plate = Column(String(7), nullable=False, unique=True, index=True)
    vehicle_type = Column(String(32), nullable=False)
    seat_count = Column(Integer, nullable=False)


class CoverageAreaModel(Base):
    __tablename__ = "coverage_areas"
    __table_args__ = (
        UniqueConstraint("vehicle_id", "city", "state", name="uq_vehicle_coverage_area"),
    )

    id = Column(Integer, primary_key=True)
    vehicle_id = Column(Integer, ForeignKey("vehicles.id"), nullable=False)
    city = Column(String(100), nullable=False)
    state = Column(String(2), nullable=False)


class AnnouncedRouteModel(Base):
    __tablename__ = "announced_routes"
    __table_args__ = (
        UniqueConstraint(
            "vehicle_id",
            "origin_city",
            "origin_state",
            "destination_city",
            "destination_state",
            name="uq_vehicle_announced_route",
        ),
    )

    id = Column(Integer, primary_key=True)
    vehicle_id = Column(Integer, ForeignKey("vehicles.id"), nullable=False)
    origin_city = Column(String(100), nullable=False)
    origin_state = Column(String(2), nullable=False)
    destination_city = Column(String(100), nullable=False)
    destination_state = Column(String(2), nullable=False)
