class DeleteAnnouncedRouteUseCase:
    def __init__(self, announced_route_repository):
        self.announced_route_repository = announced_route_repository

    def execute(self, vehicle_id: int, route_id: int):
        self.announced_route_repository.delete(vehicle_id, route_id)
