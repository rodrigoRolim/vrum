from domain.entities.announced_route import AnnouncedRoute
from domain.entities.coverage_area import CoverageArea
from domain.entities.vehicle import Vehicle
from domain.enums import VehicleType
from infra.database.models.vehicle_model import (
    AnnouncedRouteModel,
    CoverageAreaModel,
    VehicleModel,
)


def vehicle_to_domain(model: VehicleModel) -> Vehicle:
    return Vehicle(
        id=model.id,
        owner_id=model.owner_id,
        name=model.name,
        plate=model.plate,
        vehicle_type=VehicleType(model.vehicle_type),
        seat_count=model.seat_count,
    )


def vehicle_to_model(entity: Vehicle) -> VehicleModel:
    return VehicleModel(
        id=entity.id,
        owner_id=entity.owner_id,
        name=entity.name,
        plate=entity.plate,
        vehicle_type=entity.vehicle_type.value,
        seat_count=entity.seat_count,
    )


def coverage_area_to_domain(model: CoverageAreaModel) -> CoverageArea:
    return CoverageArea(
        id=model.id,
        vehicle_id=model.vehicle_id,
        city=model.city,
        state=model.state,
    )


def coverage_area_to_model(entity: CoverageArea) -> CoverageAreaModel:
    return CoverageAreaModel(
        id=entity.id,
        vehicle_id=entity.vehicle_id,
        city=entity.city,
        state=entity.state,
    )


def announced_route_to_domain(model: AnnouncedRouteModel) -> AnnouncedRoute:
    return AnnouncedRoute(
        id=model.id,
        vehicle_id=model.vehicle_id,
        origin_city=model.origin_city,
        origin_state=model.origin_state,
        destination_city=model.destination_city,
        destination_state=model.destination_state,
    )


def announced_route_to_model(entity: AnnouncedRoute) -> AnnouncedRouteModel:
    return AnnouncedRouteModel(
        id=entity.id,
        vehicle_id=entity.vehicle_id,
        origin_city=entity.origin_city,
        origin_state=entity.origin_state,
        destination_city=entity.destination_city,
        destination_state=entity.destination_state,
    )
