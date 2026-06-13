from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from domain.entities.announced_route import AnnouncedRoute
from domain.entities.coverage_area import CoverageArea
from domain.entities.vehicle import Vehicle
from domain.exceptions import (
    CoverageAreaNotFoundError,
    DuplicateCoverageAreaError,
    DuplicatePlateError,
    DuplicateRouteError,
    OwnerNotFoundError,
    RouteNotFoundError,
    VehicleNotFoundError,
)
from domain.repositories.announced_route_repository import AnnouncedRouteRepository
from domain.repositories.coverage_area_repository import CoverageAreaRepository
from domain.repositories.owner_repository import OwnerRepository
from domain.repositories.vehicle_repository import VehicleRepository
from infra.database.mappers import (
    announced_route_to_domain,
    announced_route_to_model,
    coverage_area_to_domain,
    coverage_area_to_model,
    vehicle_to_domain,
    vehicle_to_model,
)
from infra.database.models.vehicle_model import (
    AnnouncedRouteModel,
    CoverageAreaModel,
    OwnerModel,
    VehicleModel,
)


def _is_unique_error(error: IntegrityError) -> bool:
    return "unique" in str(error.orig).lower()


def _is_foreign_key_error(error: IntegrityError) -> bool:
    return "foreign" in str(error.orig).lower()


class SQLAlchemyOwnerRepository(OwnerRepository):
    def __init__(self, session: Session):
        self.session = session

    def exists(self, owner_id: int) -> bool:
        return self.session.get(OwnerModel, owner_id) is not None

    def get_all(self) -> list[OwnerModel]:
        return self.session.query(OwnerModel).order_by(OwnerModel.id).all()


class SQLAlchemyVehicleRepository(VehicleRepository):
    def __init__(self, session: Session):
        self.session = session

    def save(self, vehicle: Vehicle) -> Vehicle:
        model = vehicle_to_model(vehicle)
        self.session.add(model)
        try:
            self.session.commit()
        except IntegrityError as error:
            self.session.rollback()
            if _is_unique_error(error):
                raise DuplicatePlateError(f"Plate {vehicle.plate} already registered")
            if _is_foreign_key_error(error):
                raise OwnerNotFoundError(f"Owner {vehicle.owner_id} not found")
            raise
        self.session.refresh(model)
        return vehicle_to_domain(model)

    def get_all(self) -> list[Vehicle]:
        models = self.session.query(VehicleModel).all()
        return [vehicle_to_domain(model) for model in models]

    def get_by_id(self, vehicle_id: int) -> Vehicle:
        model = self.session.get(VehicleModel, vehicle_id)
        if model is None:
            raise VehicleNotFoundError(f"Vehicle {vehicle_id} not found")
        return vehicle_to_domain(model)

    def get_by_owner(self, owner_id: int) -> list[Vehicle]:
        if self.session.get(OwnerModel, owner_id) is None:
            raise OwnerNotFoundError(f"Owner {owner_id} not found")
        models = self.session.query(VehicleModel).filter(VehicleModel.owner_id == owner_id).all()
        return [vehicle_to_domain(model) for model in models]


class SQLAlchemyCoverageAreaRepository(CoverageAreaRepository):
    def __init__(self, session: Session):
        self.session = session

    def save(self, area: CoverageArea) -> CoverageArea:
        model = coverage_area_to_model(area)
        self.session.add(model)
        try:
            self.session.commit()
        except IntegrityError as error:
            self.session.rollback()
            if _is_unique_error(error):
                raise DuplicateCoverageAreaError("Coverage area already registered")
            if _is_foreign_key_error(error):
                raise VehicleNotFoundError(f"Vehicle {area.vehicle_id} not found")
            raise
        self.session.refresh(model)
        return coverage_area_to_domain(model)

    def get_by_vehicle(self, vehicle_id: int) -> list[CoverageArea]:
        if self.session.get(VehicleModel, vehicle_id) is None:
            raise VehicleNotFoundError(f"Vehicle {vehicle_id} not found")
        models = self.session.query(CoverageAreaModel).filter(
            CoverageAreaModel.vehicle_id == vehicle_id
        ).all()
        return [coverage_area_to_domain(model) for model in models]

    def delete(self, vehicle_id: int, area_id: int) -> None:
        model = self.session.query(CoverageAreaModel).filter(
            CoverageAreaModel.vehicle_id == vehicle_id,
            CoverageAreaModel.id == area_id,
        ).one_or_none()
        if model is None:
            raise CoverageAreaNotFoundError(f"Coverage area {area_id} not found")
        self.session.delete(model)
        self.session.commit()


class SQLAlchemyAnnouncedRouteRepository(AnnouncedRouteRepository):
    def __init__(self, session: Session):
        self.session = session

    def save(self, route: AnnouncedRoute) -> AnnouncedRoute:
        model = announced_route_to_model(route)
        self.session.add(model)
        try:
            self.session.commit()
        except IntegrityError as error:
            self.session.rollback()
            if _is_unique_error(error):
                raise DuplicateRouteError("Route already registered")
            if _is_foreign_key_error(error):
                raise VehicleNotFoundError(f"Vehicle {route.vehicle_id} not found")
            raise
        self.session.refresh(model)
        return announced_route_to_domain(model)

    def get_by_vehicle(self, vehicle_id: int) -> list[AnnouncedRoute]:
        if self.session.get(VehicleModel, vehicle_id) is None:
            raise VehicleNotFoundError(f"Vehicle {vehicle_id} not found")
        models = self.session.query(AnnouncedRouteModel).filter(
            AnnouncedRouteModel.vehicle_id == vehicle_id
        ).all()
        return [announced_route_to_domain(model) for model in models]

    def delete(self, vehicle_id: int, route_id: int) -> None:
        model = self.session.query(AnnouncedRouteModel).filter(
            AnnouncedRouteModel.vehicle_id == vehicle_id,
            AnnouncedRouteModel.id == route_id,
        ).one_or_none()
        if model is None:
            raise RouteNotFoundError(f"Route {route_id} not found")
        self.session.delete(model)
        self.session.commit()
