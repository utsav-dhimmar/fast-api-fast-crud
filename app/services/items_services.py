from fastcrud import FastCRUD
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.items import Item
from app.schemas.items import ItemCreateSchema, ItemUpdateSchema

item_crud = FastCRUD(Item)


class ItemServices:
    @staticmethod
    async def create_item(db: AsyncSession, data: ItemCreateSchema):
        return await item_crud.create(
            db, data, return_as_model=True, schema_to_select=Item
        )

    @staticmethod
    async def update_item(db: AsyncSession, data: ItemUpdateSchema):
        return await item_crud.update(db, data)

    @staticmethod
    async def get_item(db: AsyncSession, item_id: int):
        return await item_crud.get(db, id=item_id)

    @staticmethod
    async def delete_item(db: AsyncSession, item_id: int):
        return await item_crud.delete(db, id=item_id)
