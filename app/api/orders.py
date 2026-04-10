from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.deps import get_db
from app.schemas.order import OrderResponse
from app.services import order_service

router = APIRouter()


@router.get("/", response_model=list[OrderResponse])
def get_orders(db: Session = Depends(get_db)):
    return order_service.get_orders(db)


@router.post("/{driver_id}/accept", response_model=OrderResponse)
def accept_order(order_id: int, driver_id: int, db: Session = Depends(get_db)):
    order = order_service.accept_order(db, order_id, driver_id)

    if not order:
        raise HTTPException(status_code=404, detail="Order not found")

    return order

@router.get("/reset", response_model=list[OrderResponse])
def reset(db: Session = Depends(get_db)):
    return order_service.reset_orders(db)
