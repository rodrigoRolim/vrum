from infra.database.session import SessionLocal
from infra.database.repositories.sqlalchemy_vehicle_repository import (
    SQLAlchemyAnnouncedRouteRepository,
    SQLAlchemyCoverageAreaRepository,
    SQLAlchemyOwnerRepository,
    SQLAlchemyVehicleRepository,
)

def get_db():
	db = SessionLocal()
	try:
		yield db
	finally:
		db.close()

def get_vehicle_repository(db):
    return SQLAlchemyVehicleRepository(session=db)


def get_owner_repository(db):
    return SQLAlchemyOwnerRepository(session=db)


def get_coverage_area_repository(db):
    return SQLAlchemyCoverageAreaRepository(session=db)


def get_announced_route_repository(db):
    return SQLAlchemyAnnouncedRouteRepository(session=db)
