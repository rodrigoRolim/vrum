from dataclasses import dataclass


@dataclass
class CoverageArea:
    id: int | None
    vehicle_id: int
    city: str
    state: str  # 2-letter UF code, e.g. "SP"