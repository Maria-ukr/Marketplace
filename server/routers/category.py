from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from db.session import get_db
from models.category import CategoryModel
from schemas.items import Category, CategoryCreate

router = APIRouter()


class CatNotFoundException(Exception):
  pass


@router.get("/", response_model=list[Category])
async def get_categories(db: AsyncSession = Depends(get_db)) -> list[CategoryModel]:
  result = await db.execute(select(CategoryModel).order_by(CategoryModel.id))
  return list(result.scalars().all())


@router.get("/{category_name}", response_model=Category)
async def get_category(category_name: str, db: AsyncSession = Depends(get_db)) -> CategoryModel:
  result = await db.execute(select(CategoryModel).where(CategoryModel.title == category_name))
  category = result.scalar_one_or_none()
  if category is None:
    raise CatNotFoundException(f"Category - {category_name} - not found")
  return category


@router.post("/", response_model=Category, status_code=status.HTTP_201_CREATED)
async def add_category(category: CategoryCreate, db: AsyncSession = Depends(get_db)) -> CategoryModel:
  category_model = CategoryModel(title=category.title)
  db.add(category_model)
  try:
    await db.commit()
  except IntegrityError:
    await db.rollback()
    raise HTTPException(status_code=400, detail=f"Category '{category.title}' already exists")
  await db.refresh(category_model)
  return category_model
