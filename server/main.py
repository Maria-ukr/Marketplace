from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import uvicorn

from routers.category import router

app = FastAPI()

app.add_middleware(
  CORSMiddleware,
  allow_origins=['*'],
  allow_credentials=True,
  allow_methods=['*'],
  allow_headers=['*'],
)

app.include_router(router, prefix='/api/categories')

@app.get('/api')
async def home():
  return {"message": "Welcome to the Marketplace server!"}

def main() -> None:
  print("Server start!")
  uvicorn.run(app, host="127.0.0.1", port=8000)
