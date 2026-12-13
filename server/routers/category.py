
from fastapi import APIRouter
from schemas.items import Category

router = APIRouter()

@router.get("/{category_name}")
async def get_category(category_name: Category):
  return {"category": f"Category - {category_name}"}

@router.get("/")
async def get_categories():
  print("Fetching categories...")
  return {"categories": [*Category]}