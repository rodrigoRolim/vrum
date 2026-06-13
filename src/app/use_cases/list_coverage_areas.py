class ListCoverageAreasUseCase:
    def __init__(self, coverage_area_repository):
        self.coverage_area_repository = coverage_area_repository

    def execute(self, vehicle_id: int):
        return self.coverage_area_repository.get_by_vehicle(vehicle_id)
