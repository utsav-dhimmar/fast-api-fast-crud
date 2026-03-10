from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.responses import JSONResponse
from fastcrud import crud_router

from app.db.main import get_db, init_db
from app.models.models import Item
from app.schemas.schemas import ItemCreateSchema


@asynccontextmanager
async def lifespace(app:FastAPI):
    print("start")
    await init_db()
    yield
    print("end")


app = FastAPI(lifespan=lifespace)
@app.get("/")
def sayHi():
    return JSONResponse({"message": "hi"})


item_router = crud_router(
    session=get_db,
    model=Item,
    create_schema=ItemCreateSchema,
    update_schema=ItemCreateSchema,
    path="/items",
    tags=["Items"]
)
app.include_router(item_router)