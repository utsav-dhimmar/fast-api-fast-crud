from fastapi import APIRouter, Depends, HTTPException, status
from fastcrud import FastCRUD
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.main import get_db
from app.models.items import Item
from app.schemas.items import ItemCreateSchema
from app.services.items_services import ItemServices

item_crud = FastCRUD(Item)

router = APIRouter(prefix="/items", tags=["items"])


@router.get("/")
async def get_items(db: AsyncSession = Depends(get_db)):
    return await item_crud.get_multi(db)


@router.post("/")
async def add_item(payload: ItemCreateSchema, db: AsyncSession = Depends(get_db)):
    return await ItemServices.create_item(db, payload)


@router.get("/{item_id}")
async def get_item(item_id: int, db: AsyncSession = Depends(get_db)):
    item = await ItemServices.get_item(db, item_id=item_id)
    if not item:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Item not found"
        )

    return item
