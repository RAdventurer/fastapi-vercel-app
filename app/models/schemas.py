from pydantic import BaseModel

class Item(BaseModel):
    id: str
    name: str

class ItemUpdate(BaseModel):
    id: str
    name: str
