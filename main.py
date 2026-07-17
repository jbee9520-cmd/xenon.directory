from fastapi import FastAPI

app = FastAPI()

# This is your "in memory" directory (a list of dictionaries)
directory_data = [
    {"id": 1, "name": "Bolaji", "role": "Developer"},
    {"id": 2, "name": "Ella", "role": "Student"}
]

@app.get("/items")
def get_items():
    return {"directory": directory_data}
#Add the new code right there, under your existing function
@app.post("/items")
def add_item(item_name: str, quantity: int, price: float):
    new_item = {"id": len(directory_data) + 1, "name": item_name, "quantity": quantity, "price": price}
    directory_data.append(new_item)
    return {"message": "Item added!", "item": new_item}