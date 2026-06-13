from enum import Enum

class VehicleType(str, Enum):
    CAR        = "car"
    VAN        = "van"
    MINIBUS    = "minibus"
    BUS        = "bus"
    DOUBLE_DECK = "double_deck"