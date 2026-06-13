import os
import sys

from fastapi.testclient import TestClient
from hypothesis import given, settings
import hypothesis.strategies as st
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

sys.path.append(os.path.join(os.path.dirname(__file__), "..", "src"))

from infra.database.models.vehicle_model import Base, OwnerModel
from infra.web.dependencies import get_db
from main import app


valid_name = st.text(min_size=1, max_size=100).filter(lambda value: bool(value.strip()))
valid_plate = st.one_of(
    st.from_regex(r"^[A-Z]{3}[0-9]{4}$", fullmatch=True),
    st.from_regex(r"^[A-Z]{3}[0-9][A-Z][0-9]{2}$", fullmatch=True),
)
valid_vehicle_type = st.sampled_from(["car", "van", "minibus", "bus", "double_deck"])
valid_seat_count = st.integers(min_value=1, max_value=100)


def make_client():
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    Base.metadata.create_all(bind=engine)

    with TestingSessionLocal() as session:
        session.add(OwnerModel(id=42))
        session.commit()

    def override_get_db():
        db = TestingSessionLocal()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db
    return TestClient(app)


# Feature: vehicle-registration, Property 1: Vehicle Creation Round-Trip
@settings(max_examples=100)
@given(
    name=valid_name,
    plate=valid_plate,
    vehicle_type=valid_vehicle_type,
    seat_count=valid_seat_count,
)
def test_property_1_vehicle_creation_round_trip(
    name,
    plate,
    vehicle_type,
    seat_count,
):
    client = make_client()
    try:
        payload = {
            "owner_id": 42,
            "name": name,
            "plate": plate,
            "vehicle_type": vehicle_type,
            "seat_count": seat_count,
        }

        created = client.post("/vehicles", json=payload)
        assert created.status_code == 201
        created_body = created.json()
        assert created_body["id"] > 0

        found = client.get(f"/vehicles/{created_body['id']}")
        assert found.status_code == 200
        found_body = found.json()

        assert found_body == {**payload, "id": created_body["id"]}
    finally:
        app.dependency_overrides.clear()
