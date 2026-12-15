
from enum import IntEnum
from pydantic import BaseModel

class CategoryBase(BaseModel):
  title: str

class CategoryCreate(CategoryBase):
  pass

class Category(CategoryBase):
  id: int
  model_config = {"from_attributes": True}

class Rating(IntEnum):
  oneStar = 1
  twoStars = 2
  threeStars = 3
  fourStars = 4
  fiveStars = 5

class Item(BaseModel):
  title: str
  description: str | None = None
  price: float
  speed: str
  esc: int | None = None
  rating: Rating | None = None
