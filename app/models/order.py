from sqlalchemy import Column, Integer, String
from app.db.database import Base


class Order(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, index=True)
    address = Column(String, nullable=False)
    status = Column(String, default="new")
    driver_id = Column(Integer, nullable=True)
