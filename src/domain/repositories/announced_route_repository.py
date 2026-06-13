from abc import ABC, abstractmethod

from domain.entities.announced_route import AnnouncedRoute


class AnnouncedRouteRepository(ABC):
    @abstractmethod
    def save(self, route: AnnouncedRoute) -> AnnouncedRoute:
        pass

    @abstractmethod
    def get_by_vehicle(self, vehicle_id: int) -> list[AnnouncedRoute]:
        pass

    @abstractmethod
    def delete(self, vehicle_id: int, route_id: int) -> None:
        pass
