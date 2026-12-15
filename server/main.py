from fastapi import FastAPI, APIRouter
from fastapi.middleware.cors import CORSMiddleware
from core.handlers import add_handlers
import uvicorn

from routers.category import router as category_router

api_router = APIRouter(prefix="/api")
api_router.include_router(
  category_router, prefix="/categories", tags=["categories"]
)

@api_router.get('/')
async def home():
  return {"message": "Welcome to the Marketplace server!"}

app = FastAPI(title="Marketplace API")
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