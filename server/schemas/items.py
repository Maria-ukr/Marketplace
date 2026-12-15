
from enum import StrEnum, IntEnum
from pydantic import BaseModel

class Category(BaseModel):
  id: int
  title: str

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