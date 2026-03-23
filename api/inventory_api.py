from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

inventory = [
    {"item": "Laptop", "stock": 10},
    {"item": "Monitor", "stock": 4},
    {"item": "Keyboard", "stock": 20}
]

class Item(BaseModel):
    item:str
    stock:int

#get entire inventory
@app.get("/inventory")
def get_inventory():
    return inventory

#check stock of specific item
@app.get("/inventory/check/{item_name}")
def check_item(item_name:str):
    for item in inventory:
        if item["item"].strip().lower() == item_name.strip().lower():
            return {
                "item": item["item"],
                "stock": item["stock"]
            }
    return {"message": "Item not found in inventory."}
    
#add new item to inventory
@app.post("/inventory/add")
def add_item(new_item:Item):
    inventory.append(new_item.dict())
    return {"message":"Item added to inventory.","item":new_item}