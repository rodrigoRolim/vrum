class DeleteCoverageAreaUseCase:
    def __init__(self, coverage_area_repository):
        self.coverage_area_repository = coverage_area_repository

    def execute(self, vehicle_id: int, area_id: int):
        self.coverage_area_repository.delete(vehicle_id, area_id)
