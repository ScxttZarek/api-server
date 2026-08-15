#!/usr/bin/env python3
"""
API REST simples para gerenciar itens em memória.
Uso: uvicorn api_server:app --reload
"""
from typing import List, Optional
from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field
import uvicorn


app = FastAPI(
    title="Item API",
    description="API de exemplo para CRUD de itens.",
    version="1.0.0",
)


class Item(BaseModel):
    id: Optional[int] = None
    name: str = Field(..., min_length=1, max_length=100)
    description: str = Field(default="", max_length=500)
    price: float = Field(..., gt=0)


items_db: dict[int, Item] = {}
next_id = 1


@app.get("/items", response_model=List[Item], tags=["items"])
def list_items():
    """Lista todos os itens."""
    return list(items_db.values())


@app.get("/items/{item_id}", response_model=Item, tags=["items"])
def get_item(item_id: int):
    """Retorna um item pelo ID."""
    item = items_db.get(item_id)
    if item is None:
        raise HTTPException(status_code=404, detail="Item não encontrado")
    return item


@app.post("/items", response_model=Item, status_code=status.HTTP_201_CREATED, tags=["items"])
def create_item(item: Item):
    """Cria um novo item."""
    global next_id
    item.id = next_id
    next_id += 1
    items_db[item.id] = item
    return item


@app.put("/items/{item_id}", response_model=Item, tags=["items"])
def update_item(item_id: int, updated_item: Item):
    """Atualiza um item existente."""
    if item_id not in items_db:
        raise HTTPException(status_code=404, detail="Item não encontrado")
    updated_item.id = item_id
    items_db[item_id] = updated_item
    return updated_item


@app.delete("/items/{item_id}", status_code=status.HTTP_204_NO_CONTENT, tags=["items"])
def delete_item(item_id: int):
    """Remove um item."""
    if item_id not in items_db:
        raise HTTPException(status_code=404, detail="Item não encontrado")
    del items_db[item_id]
    return None


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)