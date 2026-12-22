# from typing import Optional 
# from fastapi import FastAPI
# from pydantic import BaseModel

# app = FastAPI()

# class Item(BaseModel):
#     name: str
#     price: float
# class ItemUpdate(BaseModel):
#     name: Optional[str] = None
#     price: Optional[float] = None

# items = {1: {"name":"laptop","price":50000}}

# @app.get("/items/{item_id}")
# def get_item(item_id: int):
#     return items.get(item_id,{"error": "item not found"})

# @app.post("/items")
# def create_item(item_id:int,item:Item):
#     items[item_id] = item.model_dump()
#     return{"message": "created","item": items[item_id]}

# @app.put("/items/{item_id}")
# def replace_item(item_id:int,item:Item):
#     items[item_id] = item.model_dump()
#     return{"message": "replaced","item":items[item_id]}

# @app.patch("/items/{item_id}")
# def update_item(item_id: int, item: ItemUpdate):
#     if item_id not in items:
#       return {"error":"item not found"}
#     stored_item = items[item_id]
#     update_data = item.model_dump(exclude_unset=True)
#     stored_item.update(update_data)
#     return{"message": "updated","item":stored_item} 
# @app.delete("/items/{item_id}")
# def delete_item(item_id: int):
#     if item_id not in items:
#         return{"error": "item not found"}
#     deleted = items.pop(item_id)
#     return{"message":"deleted","item":deleted} 




from typing import Optional 
from fastapi import FastAPI ,HTTPException
from pydantic import BaseModel


app = FastAPI()

class Title(BaseModel):
    title: str
    priority: str
    completed: bool = False
class Titleupdate(BaseModel):
    title:Optional[str] = None
    priority:Optional[str] = None
    completed: Optional[bool] = None

items = {1: {"title":"bda","priority":"bussines related","completed":False}}



@app.get("/items")
def get_all_items():
    return items

@app.get("/items/{item_id}")
def get_item(item_id: int):
    if item_id not in items:
        raise HTTPException(status_code= 404, detail ="item not found")
    return items[item_id]

@app.post("/items")
def create_items(item_id:int,item:Title):
    items[item_id] = item.model_dump()
    return{"message": "created","item": items[item_id]}

@app.put("/items/{item_id}")
def replace_item(item_id:int,item:Title):
    items[item_id] = item.model_dump()
    return{"message": "replaced","item":items[item_id]}


@app.patch("/items/{item_id}")
def update_item(item_id: int, item:Titleupdate):
   if item_id not in items:
       return {"error":"item not found"}
   stored_item = items[item_id]
   update_data = item.model_dump(exclude_unset=True)
   stored_item.update(update_data)
   return{"message": "updated","item":stored_item} 


@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    if item_id not in items:
        return{"error": "item not found"}
    deleted = items.pop(item_id)
    return{"message":"deleted","item":"deleted"}






    