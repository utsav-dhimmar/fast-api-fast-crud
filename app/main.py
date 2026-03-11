from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.responses import JSONResponse
from fastcrud import crud_router
from scalar_fastapi import get_scalar_api_reference

from app.db.main import get_db, init_db
from app.models.models import Item
from app.schemas.schemas import ItemCreateSchema


@asynccontextmanager
async def lifespan(app: FastAPI):
    print("start")
    await init_db()
    yield
    print("end")


app = FastAPI(lifespan=lifespan)


@app.get("/")
def sayHi():
    return JSONResponse({"message": "hi"})


item_router = crud_router(
    session=get_db,
    model=Item,
    create_schema=ItemCreateSchema,
    update_schema=ItemCreateSchema,
    path="/items",
    tags=["Items"],
)
app.include_router(item_router)


@app.get("/scalar-docs", include_in_schema=False)
async def scaler_docs():
    return get_scalar_api_reference(
        openapi_url=app.openapi_url,
    )
