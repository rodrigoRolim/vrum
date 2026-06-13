class GetAllVehiclesUseCase:
    def __init__(self, vehicle_repository):
        self.vehicle_repository = vehicle_repository

    def execute(self):
        return self.vehicle_repository.get_all()
