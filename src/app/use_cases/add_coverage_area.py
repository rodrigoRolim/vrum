from domain.entities.coverage_area import CoverageArea


class AddCoverageAreaUseCase:
    def __init__(self, coverage_area_repository):
        self.coverage_area_repository = coverage_area_repository

    def execute(self, vehicle_id: int, city: str, state: str):
        area = CoverageArea(id=None, vehicle_id=vehicle_id, city=city, state=state)
        return self.coverage_area_repository.save(area)
