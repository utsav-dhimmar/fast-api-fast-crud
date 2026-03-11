from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException
from fastapi.requests import Request
from fastapi.responses import JSONResponse
from scalar_fastapi import get_scalar_api_reference

from app.api.v1.items import router as item_router
from app.db.main import init_db


@asynccontextmanager
async def lifespan(app: FastAPI):
    print("start")
    await init_db()
    yield
    print("end")


app = FastAPI(lifespan=lifespan)


@app.exception_handler(HTTPException)
async def http_error_handler(request: Request, exc: HTTPException):
    print(exc)
    return JSONResponse(status_code=exc.status_code, content={"detail": exc.detail})


@app.exception_handler(Exception)
async def global_error_handler(request: Request, exc: Exception):
    return JSONResponse(
        status_code=500,
        content={"detail": "Internal server error", "error": str(exc)},
    )


@app.get("/")
def sayHi():
    return JSONResponse({"message": "hi"})


app.include_router(item_router)


@app.get("/scalar-docs", include_in_schema=False)
async def scaler_docs():
    return get_scalar_api_reference(
        openapi_url=app.openapi_url,
    )
