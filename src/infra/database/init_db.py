from infra.database.models.vehicle_model import Base
from infra.database.session import engine


def init_db() -> None:
    Base.metadata.create_all(bind=engine)
