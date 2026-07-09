from pydantic import BaseModel, Field
from enum import Enum

class StatusMenu(str, Enum):
    AVAILABLE = 'AVAILABLE'
    OUT_OF_STOCK = 'OUT_OF_STOCK'

class CreateMenu(BaseModel):
    dish_code: str
    dish_name: str = Field(min_length=1)
    calorie_count: int = Field(gt=0)
    price: float = Field(gt=0)
    status: StatusMenu
    
    
class UpdateMenu(BaseModel):
    dish_code: str
    dish_name: str
    calorie_count: int
    price: float
    status: StatusMenu
    
