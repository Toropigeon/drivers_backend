from pydantic import BaseModel
from typing import Optional


class OrderResponse(BaseModel):
    id: int
    address: str
    status: str
    driver_id: Optional[int]

    class Config:
        from_attributes = True