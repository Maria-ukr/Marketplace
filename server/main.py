from contextlib import asynccontextmanager
from fastapi import FastAPI, APIRouter
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import text
from db.session import engine
from core.handlers import add_handlers
import uvicorn

from routers.category import router as category_router
from routers.health import router as health_router

api_router = APIRouter(prefix="/api")
api_router.include_router(
  category_router, prefix="/categories", tags=["categories"]
)
api_router.include_router(health_router, prefix="/v1", tags=["health"])

@api_router.get('/')
async def home():
  return {"message": "Welcome to the Marketplace server!"}

@asynccontextmanager
async def lifespan(app: FastAPI):
  async with engine.connect() as connection:
    await connection.execute(text("SELECT 1"))
  yield
  await engine.dispose()


app = FastAPI(title="Marketplace API", lifespan=lifespan)
app.include_router(api_router)

add_handlers(app)

app.add_middleware(
  CORSMiddleware,
  allow_origins=['*'],
  allow_credentials=True,
  allow_methods=['*'],
  allow_headers=['*'],
)

def main() -> None:
  print("Server start!")
  uvicorn.run(app, host="127.0.0.1", port=8000, reload=True)

if __name__ == "__main__":
  main()
