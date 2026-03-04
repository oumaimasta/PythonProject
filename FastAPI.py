from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

# Create an app
app = FastAPI()

class Item(BaseModel):
    text: str
    is_done: bool = False

#creation d'une liste
items = []

# define a path for HTTP Get method
@app.get("/")
def root():
    return {"Hello": "World"}

@app.post("/items")
def create_item(item: Item):
    items.append(item)
    return item

#affiche un élément spécifique
@app.get("/items/{item_id}", response_model=Item)
def get_item(item_id: int) -> Item:
    if item_id < len(items):
        return items[item_id]
    else:
        raise HTTPException(status_code=404, detail=f"Item {item_id} not found")

# this endpoint uses a query parameter 'limit'
@app.get("/items/", response_model=list[Item])
def list_items(limit: int = 10):
    return items[0:limit]