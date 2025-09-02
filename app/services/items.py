from typing import List
from app.models.schemas import Item, ItemUpdate

def list_items() -> List[Item]:
    return [Item(id="1", name="alpha"), Item(id="2", name="beta")]

def update_item_logic(update: ItemUpdate) -> Item:
    return Item(id=update.id, name=update.name)
