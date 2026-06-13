from dataclasses import dataclass


@dataclass
class AnnouncedRoute:
    id: int | None
    vehicle_id: int
    origin_city: str
    origin_state: str
    destination_city: str
    destination_state: str