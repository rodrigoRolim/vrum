import re

from pydantic import BaseModel, field_validator

from domain.enums import VehicleType


PLATE_OLD = re.compile(r"^[A-Z]{3}[0-9]{4}$")
PLATE_MERCOSUL = re.compile(r"^[A-Z]{3}[0-9][A-Z][0-9]{2}$")
VALID_UF = {
    "AC",
    "AL",
    "AP",
    "AM",
    "BA",
    "CE",
    "DF",
    "ES",
    "GO",
    "MA",
    "MT",
    "MS",
    "MG",
    "PA",
    "PB",
    "PR",
    "PE",
    "PI",
    "RJ",
    "RN",
    "RS",
    "RO",
    "RR",
    "SC",
    "SP",
    "SE",
    "TO",
}


class CreateVehicleRequest(BaseModel):
    owner_id: int
    name: str
    plate: str
    vehicle_type: VehicleType
    seat_count: int

    @field_validator("owner_id")
    @classmethod
    def owner_id_positive(cls, value: int) -> int:
        if value <= 0:
            raise ValueError("owner_id must be a positive integer")
        return value

    @field_validator("name")
    @classmethod
    def name_not_blank(cls, value: str) -> str:
        if not value or not value.strip():
            raise ValueError("name is required and cannot be blank")
        if len(value) > 100:
            raise ValueError("name must not exceed 100 characters")
        return value

    @field_validator("plate")
    @classmethod
    def plate_format(cls, value: str) -> str:
        if not value:
            raise ValueError("plate is required")
        if not (PLATE_OLD.fullmatch(value) or PLATE_MERCOSUL.fullmatch(value)):
            raise ValueError("plate must match format ABC1234 or ABC1D23")
        return value

    @field_validator("seat_count")
    @classmethod
    def seat_count_range(cls, value: int) -> int:
        if value < 1 or value > 100:
            raise ValueError("seat_count must be an integer in [1, 100]")
        return value


class VehicleResponse(BaseModel):
    id: int
    owner_id: int
    name: str
    plate: str
    vehicle_type: VehicleType
    seat_count: int

    model_config = {"from_attributes": True}


class CreateCoverageAreaRequest(BaseModel):
    city: str
    state: str

    @field_validator("city")
    @classmethod
    def city_not_blank(cls, value: str) -> str:
        if not value or not value.strip():
            raise ValueError("city is required and cannot be blank")
        if len(value) > 100:
            raise ValueError("city must not exceed 100 characters")
        return value

    @field_validator("state")
    @classmethod
    def state_valid_uf(cls, value: str) -> str:
        state = value.upper()
        if state not in VALID_UF:
            raise ValueError("state must be a valid 2-letter Brazilian UF code")
        return state


class CoverageAreaResponse(BaseModel):
    id: int
    vehicle_id: int
    city: str
    state: str

    model_config = {"from_attributes": True}


class CreateAnnouncedRouteRequest(BaseModel):
    origin_city: str
    origin_state: str
    destination_city: str
    destination_state: str

    @field_validator("origin_city", "destination_city")
    @classmethod
    def city_not_blank(cls, value: str) -> str:
        if not value or not value.strip():
            raise ValueError("city is required and cannot be blank")
        if len(value) > 100:
            raise ValueError("city must not exceed 100 characters")
        return value

    @field_validator("origin_state", "destination_state")
    @classmethod
    def state_valid_uf(cls, value: str) -> str:
        state = value.upper()
        if state not in VALID_UF:
            raise ValueError("state must be a valid 2-letter Brazilian UF code")
        return state


class AnnouncedRouteResponse(BaseModel):
    id: int
    vehicle_id: int
    origin_city: str
    origin_state: str
    destination_city: str
    destination_state: str

    model_config = {"from_attributes": True}
