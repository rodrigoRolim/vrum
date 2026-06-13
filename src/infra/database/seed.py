from infra.database.init_db import init_db
from infra.database.models.vehicle_model import (
    AnnouncedRouteModel,
    CoverageAreaModel,
    OwnerModel,
    VehicleModel,
)
from infra.database.session import SessionLocal


def seed_database() -> None:
    init_db()

    db = SessionLocal()
    try:
        db.merge(OwnerModel(id=42))
        db.merge(OwnerModel(id=77))
        db.commit()

        db.merge(
            VehicleModel(
                id=1,
                owner_id=42,
                name="Sprinter Executiva",
                plate="ABC1D23",
                vehicle_type="van",
                seat_count=15,
            )
        )
        db.merge(
            VehicleModel(
                id=2,
                owner_id=42,
                name="Micro Onibus Azul",
                plate="XYZ9876",
                vehicle_type="minibus",
                seat_count=28,
            )
        )
        db.merge(
            VehicleModel(
                id=3,
                owner_id=77,
                name="Onibus Executivo",
                plate="JKL9M12",
                vehicle_type="bus",
                seat_count=46,
            )
        )
        db.commit()

        db.merge(CoverageAreaModel(id=1, vehicle_id=1, city="Fortaleza", state="CE"))
        db.merge(CoverageAreaModel(id=2, vehicle_id=1, city="Caucaia", state="CE"))
        db.merge(CoverageAreaModel(id=3, vehicle_id=2, city="Recife", state="PE"))

        db.merge(
            AnnouncedRouteModel(
                id=1,
                vehicle_id=1,
                origin_city="Fortaleza",
                origin_state="CE",
                destination_city="Natal",
                destination_state="RN",
            )
        )
        db.merge(
            AnnouncedRouteModel(
                id=2,
                vehicle_id=2,
                origin_city="Recife",
                origin_state="PE",
                destination_city="Joao Pessoa",
                destination_state="PB",
            )
        )

        db.commit()
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()


if __name__ == "__main__":
    seed_database()
    print("SQLite database seeded successfully.")
