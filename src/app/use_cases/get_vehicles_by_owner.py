class GetVehiclesByOwnerUseCase:
    def __init__(self, vehicle_repository):
        self.vehicle_repository = vehicle_repository

    def execute(self, owner_id: int):
        return self.vehicle_repository.get_by_owner(owner_id)
