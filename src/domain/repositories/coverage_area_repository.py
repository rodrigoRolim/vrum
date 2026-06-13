from abc import ABC, abstractmethod

from domain.entities.coverage_area import CoverageArea


class CoverageAreaRepository(ABC):
    @abstractmethod
    def save(self, area: CoverageArea) -> CoverageArea:
        pass

    @abstractmethod
    def get_by_vehicle(self, vehicle_id: int) -> list[CoverageArea]:
        pass

    @abstractmethod
    def delete(self, vehicle_id: int, area_id: int) -> None:
        pass
