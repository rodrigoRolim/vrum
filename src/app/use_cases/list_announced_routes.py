class ListAnnouncedRoutesUseCase:
    def __init__(self, announced_route_repository):
        self.announced_route_repository = announced_route_repository

    def execute(self, vehicle_id: int):
        return self.announced_route_repository.get_by_vehicle(vehicle_id)
