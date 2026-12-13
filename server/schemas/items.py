
from enum import StrEnum, IntEnum
from pydantic import BaseModel

class Category(StrEnum):
  bpla = "bpla"
  nrk = "nrk"
  reb = "reb"
  rer = "rer"
  shi = "shi"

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