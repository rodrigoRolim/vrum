from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.use_cases.add_announced_route import AddAnnouncedRouteUseCase
from app.use_cases.add_coverage_area import AddCoverageAreaUseCase
from app.use_cases.create_vehicle import CreateVehicleUseCase
from app.use_cases.delete_announced_route import DeleteAnnouncedRouteUseCase
from app.use_cases.delete_coverage_area import DeleteCoverageAreaUseCase
from app.use_cases.get_all_vehicles import GetAllVehiclesUseCase
from app.use_cases.get_vehicle_by_id import GetVehicleByIdUseCase
from app.use_cases.get_vehicles_by_owner import GetVehiclesByOwnerUseCase
from app.use_cases.list_announced_routes import ListAnnouncedRoutesUseCase
from app.use_cases.list_coverage_areas import ListCoverageAreasUseCase
from domain.exceptions import (
    CoverageAreaNotFoundError,
    DuplicateCoverageAreaError,
    DuplicatePlateError,
    DuplicateRouteError,
    OwnerNotFoundError,
    RouteNotFoundError,
    SameOriginDestinationError,
    VehicleNotFoundError,
)
from infra.web.dependencies import (
    get_announced_route_repository,
    get_coverage_area_repository,
    get_db,
    get_owner_repository,
    get_vehicle_repository,
)
from infra.web.schemas.vehicle_schema import (
    AnnouncedRouteResponse,
    CoverageAreaResponse,
    CreateAnnouncedRouteRequest,
    CreateCoverageAreaRequest,
    CreateVehicleRequest,
    VehicleResponse,
)

router = APIRouter(prefix="/vehicles", tags=["vehicles"])


@router.post("", response_model=VehicleResponse, status_code=201)
def create_vehicle(body: CreateVehicleRequest, db: Session = Depends(get_db)):
    use_case = CreateVehicleUseCase(
        get_vehicle_repository(db),
        get_owner_repository(db),
    )
    try:
        vehicle = use_case.execute(
            owner_id=body.owner_id,
            name=body.name,
            plate=body.plate,
            vehicle_type=body.vehicle_type,
            seat_count=body.seat_count,
        )
        return VehicleResponse.model_validate(vehicle)
    except OwnerNotFoundError:
        raise HTTPException(status_code=422, detail="owner_id must reference an existing owner")
    except DuplicatePlateError:
        raise HTTPException(status_code=409, detail="A vehicle with this plate is already registered")


@router.get("", response_model=list[VehicleResponse], status_code=200)
def list_vehicles(owner_id: int | None = None, db: Session = Depends(get_db)):
    try:
        if owner_id is None:
            vehicles = GetAllVehiclesUseCase(get_vehicle_repository(db)).execute()
        else:
            vehicles = GetVehiclesByOwnerUseCase(get_vehicle_repository(db)).execute(owner_id)
        return [VehicleResponse.model_validate(vehicle) for vehicle in vehicles]
    except OwnerNotFoundError:
        raise HTTPException(status_code=404, detail="Owner not found")


@router.get("/{vehicle_id}", response_model=VehicleResponse, status_code=200)
def get_vehicle(vehicle_id: int, db: Session = Depends(get_db)):
    if vehicle_id <= 0:
        raise HTTPException(status_code=422, detail="id must be a positive integer")
    try:
        vehicle = GetVehicleByIdUseCase(get_vehicle_repository(db)).execute(vehicle_id)
        return VehicleResponse.model_validate(vehicle)
    except VehicleNotFoundError:
        raise HTTPException(status_code=404, detail="Vehicle not found")


@router.post("/{vehicle_id}/coverage-areas", response_model=CoverageAreaResponse, status_code=201)
def add_coverage_area(
    vehicle_id: int,
    body: CreateCoverageAreaRequest,
    db: Session = Depends(get_db),
):
    try:
        area = AddCoverageAreaUseCase(get_coverage_area_repository(db)).execute(
            vehicle_id=vehicle_id,
            city=body.city,
            state=body.state,
        )
        return CoverageAreaResponse.model_validate(area)
    except VehicleNotFoundError:
        raise HTTPException(status_code=404, detail="Vehicle not found")
    except DuplicateCoverageAreaError:
        raise HTTPException(status_code=409, detail="This coverage area is already registered for this vehicle")


@router.get("/{vehicle_id}/coverage-areas", response_model=list[CoverageAreaResponse], status_code=200)
def list_coverage_areas(vehicle_id: int, db: Session = Depends(get_db)):
    try:
        areas = ListCoverageAreasUseCase(get_coverage_area_repository(db)).execute(vehicle_id)
        return [CoverageAreaResponse.model_validate(area) for area in areas]
    except VehicleNotFoundError:
        raise HTTPException(status_code=404, detail="Vehicle not found")


@router.delete("/{vehicle_id}/coverage-areas/{area_id}", status_code=204)
def delete_coverage_area(vehicle_id: int, area_id: int, db: Session = Depends(get_db)):
    try:
        DeleteCoverageAreaUseCase(get_coverage_area_repository(db)).execute(vehicle_id, area_id)
    except CoverageAreaNotFoundError:
        raise HTTPException(status_code=404, detail="Coverage area not found")


@router.post("/{vehicle_id}/routes", response_model=AnnouncedRouteResponse, status_code=201)
def add_announced_route(
    vehicle_id: int,
    body: CreateAnnouncedRouteRequest,
    db: Session = Depends(get_db),
):
    try:
        route = AddAnnouncedRouteUseCase(get_announced_route_repository(db)).execute(
            vehicle_id=vehicle_id,
            origin_city=body.origin_city,
            origin_state=body.origin_state,
            destination_city=body.destination_city,
            destination_state=body.destination_state,
        )
        return AnnouncedRouteResponse.model_validate(route)
    except SameOriginDestinationError:
        raise HTTPException(status_code=422, detail="Origin and destination cannot be the same")
    except VehicleNotFoundError:
        raise HTTPException(status_code=404, detail="Vehicle not found")
    except DuplicateRouteError:
        raise HTTPException(status_code=409, detail="This route is already announced for this vehicle")


@router.get("/{vehicle_id}/routes", response_model=list[AnnouncedRouteResponse], status_code=200)
def list_announced_routes(vehicle_id: int, db: Session = Depends(get_db)):
    try:
        routes = ListAnnouncedRoutesUseCase(get_announced_route_repository(db)).execute(vehicle_id)
        return [AnnouncedRouteResponse.model_validate(route) for route in routes]
    except VehicleNotFoundError:
        raise HTTPException(status_code=404, detail="Vehicle not found")


@router.delete("/{vehicle_id}/routes/{route_id}", status_code=204)
def delete_announced_route(vehicle_id: int, route_id: int, db: Session = Depends(get_db)):
    try:
        DeleteAnnouncedRouteUseCase(get_announced_route_repository(db)).execute(vehicle_id, route_id)
    except RouteNotFoundError:
        raise HTTPException(status_code=404, detail="Announced route not found")
