from typing import Optional 
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class trip(BaseModel):
    place: str
    price: int

class trip_visited(BaseModel):
    place :Optional[str] = None
    price : Optional[int] = None
    
place_visited = {1: {"place":"oosur","price":3000},
                      2: {"place":"coorg","price":4500},
                      3: {"place":"mysore","price":3500},
                      4: {"place":"kerala","price":4600}}


@app.get("/place_visited/{place_id}")
def get_place(place_id: int):
    return place_visited.get(place_id,{"error": "place not found"})

@app.post("/place_visited")
def visiting_places(place_id:int,place_visited:trip_visited):
    place_visited[place_id] = place_visited.model_dump()
    return{"message": "created","place_visited": place_visited[place_id]}

app.put("/place_visited/{place_id}")
def place_replaced(place_id:int,item:trip_visited):
    place_visited[place_id] =place_visited.model_dump()
    return{"message": "replaced","place_visited":place_visited[place_id]}
