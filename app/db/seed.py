from app.db.database import SessionLocal
from app.models.order import Order


def seed():
    db = SessionLocal()

    if db.query(Order).count() == 0:
        db.add_all([
            Order(address="Moscow, Lenina 1"),
            Order(address="SPB, Nevsky 10"),
            Order(address="Kazan, Bauman 5"),
        ])
        db.commit()

    db.close()
