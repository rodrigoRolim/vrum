class GetVehicleByIdUseCase:
    def __init__(self, vehicle_repository):
        self.vehicle_repository = vehicle_repository

    def execute(self, vehicle_id: int):
        return self.vehicle_repository.get_by_id(vehicle_id)
