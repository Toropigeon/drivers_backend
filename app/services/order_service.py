from sqlalchemy.orm import Session
from app.models.order import Order


def get_orders(db: Session):
    return db.query(Order).all()


def accept_order(db: Session, order_id: int, driver_id: int):
    order = db.query(Order).filter(order_id == Order.id).first()

    if not order:
        return None

    if order.status == "accepted":
        return order

    order.status = "accepted"
    order.driver_id = driver_id

    db.commit()
    db.refresh(order)

    return order

def reset_orders(db: Session):
    db.query(Order).delete()

    db.add_all([
        Order(address="Moscow"),
        Order(address="SPB"),
        Order(address="Kazan"),
    ])

    db.commit()

    return db.query(Order).all()
