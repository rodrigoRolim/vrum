from abc import ABC, abstractmethod

from domain.entities.vehicle import Vehicle


class VehicleRepository(ABC):
    @abstractmethod
    def save(self, vehicle: Vehicle) -> Vehicle:
        pass

    @abstractmethod
    def get_all(self) -> list[Vehicle]:
        pass

    @abstractmethod
    def get_by_id(self, vehicle_id: int) -> Vehicle:
        pass

    @abstractmethod
    def get_by_owner(self, owner_id: int) -> list[Vehicle]:
        pass
