class DuplicatePlateError(Exception):
    """Raised when a plate already exists in the repository."""


class VehicleNotFoundError(Exception):
    """Raised when a vehicle id does not match any record."""


class OwnerNotFoundError(Exception):
    """Raised when owner_id does not reference an existing owner."""


class DuplicateCoverageAreaError(Exception):
    """Raised when city and state already exist for this vehicle."""


class CoverageAreaNotFoundError(Exception):
    """Raised when a coverage area id does not match any record."""


class DuplicateRouteError(Exception):
    """Raised when a route already exists for this vehicle."""


class RouteNotFoundError(Exception):
    """Raised when a route id does not match any record."""


class SameOriginDestinationError(Exception):
    """Raised when origin and destination city and state are identical."""
