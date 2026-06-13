from domain.entities.vehicle import Vehicle
from domain.exceptions import OwnerNotFoundError


class CreateVehicleUseCase:
    def __init__(self, vehicle_repository, owner_repository):
        self.vehicle_repository = vehicle_repository
        self.owner_repository = owner_repository

    def execute(self, owner_id: int, name: str, plate: str, vehicle_type, seat_count: int):
        if not self.owner_repository.exists(owner_id):
            raise OwnerNotFoundError(f"Owner {owner_id} not found")

        vehicle = Vehicle(
            id=None,
            owner_id=owner_id,
            name=name,
            plate=plate,
            vehicle_type=vehicle_type,
            seat_count=seat_count,
        )
        return self.vehicle_repository.save(vehicle)
