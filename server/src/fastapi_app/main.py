from fastapi import FastAPI
from enum import StrEnum, IntEnum
from pydantic import BaseModel
import uvicorn

class Category(StrEnum):
  psychologyBooks = "psychology-books"
  nonFictionBooks = "non-fiction-books"
  fictionBooks = "fiction-books"
  historicalNovels = "historical-novels"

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
  genre: str
  numberOfPages: int | None = None
  rating: Rating | None = None

app = FastAPI()

@app.get("/categories/{category_name.lower()}")
async def get_category(category_name: Category):
  return {"message": f"Category - {category_name}"}

@app.get("/categories")
async def get_categories():
  print("Fetching categories...")
  return {"categories": [*Category]}

@app.get("/")
async def root():
  return{"message": "Hello, FastAPI!"}

def main() -> None:
  print("Server start!")
  uvicorn.run(app, host="127.0.0.1", port=8000)
