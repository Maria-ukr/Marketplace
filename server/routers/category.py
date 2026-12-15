
from fastapi import APIRouter, status, HTTPException
from schemas.items import Category

categories_db: list[dict] = [
  {"id": "1", "title": "bpla"},
  {"id": "2", "title": "nrk"},
  {"id": "3", "title": "reb"},
  {"id": "4", "title": "rer"},
  {"id": "5", "title": "shi"},
]

router = APIRouter()


class CatNotFoundException(Exception): ...

@router.get("/{category_name}")
async def get_category(category_name: str) -> Category:
  cat = {c["title"]: c for c in categories_db}.get(category_name)
  if not cat:
    raise CatNotFoundException(f"Category - {category_name} - not found")
  return cat

@router.get("/")
async def get_categories():
  print("Fetching categories...")
  return {"categories": categories_db}

@router.post("/", status_code=status.HTTP_201_CREATED)
async def add_category(category: Category) -> Category:
  categories_ids = {c["id"] for c in categories_db}
  if str(category.id) in categories_ids:
    raise HTTPException(status_code = 400, detail=f"Category with this id {category.id} already exists!",)

  category_record = category.model_dump()
  categories_db.append(category_record)
  print(f"added new category - {category_record}")
  return category_record