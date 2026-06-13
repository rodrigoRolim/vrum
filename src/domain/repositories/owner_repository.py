from abc import ABC, abstractmethod


class OwnerRepository(ABC):
    @abstractmethod
    def exists(self, owner_id: int) -> bool:
        pass

    @abstractmethod
    def get_all(self):
        pass
