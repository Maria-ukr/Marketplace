import asyncio

from sqlalchemy import select

from db.session import SessionLocal
from models.category import CategoryModel

INITIAL_CATEGORIES = ["bpla", "nrk", "reb", "rer", "shi"]

async def seed() -> None:
    async with SessionLocal() as db:
        for title in INITIAL_CATEGORIES:
            existing = await db.scalar(select(CategoryModel).where(CategoryModel.title == title))
            if existing is None:
                db.add(CategoryModel(title=title))
        await db.commit()


if __name__ == "__main__":
    asyncio.run(seed())
