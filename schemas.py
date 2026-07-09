from pydantic import BaseModel, Field, validator
from typing import Optional, Literal

class MenuItemBase(BaseModel):
    dish_code: str = Field(..., min_length=1)
    dish_name: str = Field(..., min_length=1)
    calorie_count: int = Field(..., gt=0)
    price: float = Field(..., gt=0)
    status: Literal["AVAILABLE", "OUT_OF_STOCK"] = "AVAILABLE"

class MenuItemCreate(MenuItemBase):
    pass

class MenuItemUpdate(BaseModel):
    dish_code: Optional[str] = Field(None, min_length=1)
    dish_name: Optional[str] = Field(None, min_length=1)
    calorie_count: Optional[int] = Field(None, gt=0)
    price: Optional[float] = Field(None, gt=0)
    status: Optional[Literal["AVAILABLE", "OUT_OF_STOCK"]] = None

class MenuItemResponse(MenuItemBase):
    id: int

    class Config:
        from_attributes = True