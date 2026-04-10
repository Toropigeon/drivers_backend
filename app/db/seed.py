from app.db.database import SessionLocal
from app.models.order import Order


def seed():
    db = SessionLocal()

    if db.query(Order).count() == 0:
        db.add_all([
            Order(address="Москва, Ленина 1"),
            Order(address="СПб, Невский 10"),
            Order(address="Казань, Баумана 5"),
        ])
        db.commit()

    db.close()
