"""Small FastAPI practice application.

Install dependencies: pip install fastapi "uvicorn[standard]"
Run in this directory: uvicorn app:app --reload
"""

from fastapi import FastAPI, HTTPException, Query, status
from pydantic import BaseModel, Field


app = FastAPI(title="Python Interview API")


class ItemCreate(BaseModel):
    name: str = Field(min_length=2, max_length=50)
    price: float = Field(gt=0)


class Item(ItemCreate):
    id: int


items: dict[int, Item] = {
    1: Item(id=1, name="Keyboard", price=25),
}
next_id = 2


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/items", response_model=list[Item])
def list_items(limit: int = Query(default=10, ge=1, le=100)):
    return list(items.values())[:limit]


@app.get("/items/{item_id}", response_model=Item)
def get_item(item_id: int):
    item = items.get(item_id)
    if item is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Item not found")
    return item


@app.post("/items", response_model=Item, status_code=status.HTTP_201_CREATED)
def create_item(payload: ItemCreate):
    global next_id
    item = Item(id=next_id, **payload.model_dump())
    items[next_id] = item
    next_id += 1
    return item

