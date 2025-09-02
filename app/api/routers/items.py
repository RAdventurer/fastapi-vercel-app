from fastapi import APIRouter
from app.models.schemas import Item, ItemUpdate
from app.services.items import list_items, update_item_logic

router = APIRouter()

@router.get("/", summary="List items")
def items():
    return {"message": "Welcome to the BRANCH items route!", "data": list_items()}

@router.get("/update/", summary="Update an item (demo)")
def update_item():
    result = update_item_logic(ItemUpdate(id="demo", name="example"))
    return {"message": "Welcome to the BRANCH update item route!", "result": result}
