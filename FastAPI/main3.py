from fastapi import FastAPI

app = FastAPI()

#users_details with optional query parameter 
@app.get("/users")
def get_users(name : str = None):
    return {"name" : name}

#item with default query parameter
@app.get("/items")
def get_item(items : int = 10):
    return {"items": items}

#multiple query parameters
@app.get("/products")
def get_products(name : str = None, price : float = 0.0):
    return { "name" : name, "price" : price }