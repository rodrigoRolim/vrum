from domain.entities.announced_route import AnnouncedRoute
from domain.exceptions import SameOriginDestinationError


class AddAnnouncedRouteUseCase:
    def __init__(self, announced_route_repository):
        self.announced_route_repository = announced_route_repository

    def execute(
        self,
        vehicle_id: int,
        origin_city: str,
        origin_state: str,
        destination_city: str,
        destination_state: str,
    ):
        if origin_city == destination_city and origin_state == destination_state:
            raise SameOriginDestinationError("Origin and destination cannot be the same")

        route = AnnouncedRoute(
            id=None,
            vehicle_id=vehicle_id,
            origin_city=origin_city,
            origin_state=origin_state,
            destination_city=destination_city,
            destination_state=destination_state,
        )
        return self.announced_route_repository.save(route)
