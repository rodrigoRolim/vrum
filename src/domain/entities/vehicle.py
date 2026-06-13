from dataclasses import dataclass
from domain.enums import VehicleType

@dataclass
class Vehicle:
    id: int | None
    owner_id: int
    name: str
    plate: str
    vehicle_type: VehicleType
    seat_count: int