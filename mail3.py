
from typing import Optional
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

# Product model
class Product(BaseModel):
    product_name: str
    cost_price: float
    selling_price: float

# Model for partial update
class ProductUpdate(BaseModel):
    product_name: Optional[str] = None
    cost_price: Optional[float] = None
    selling_price: Optional[float] = None

# Sample data
products = {
    1: {
        "product_name": "Laptop",
        "cost_price": 40000,
        "selling_price": 45000
    }
}

# 1. GET - Get all products
@app.get("/products")
def get_all_products():
    return products

# GET - Get a particular product
@app.get("/products/{product_id}")
def get_product(product_id: int):
    if product_id not in products:
        raise HTTPException(status_code=404, detail="Product not found")
    return products[product_id]

# 2. POST - Create a new product
@app.post("/products")
def create_product(product_id: int, product: Product):
    products[product_id] = product.model_dump()
    return {"message": "Created", "product": products[product_id]}

# 3. PUT - Replace complete product details
@app.put("/products/{product_id}")
def replace_product(product_id: int, product: Product):
    if product_id not in products:
        raise HTTPException(status_code=404, detail="Product not found")

    products[product_id] = product.model_dump()
    return {"message": "Replaced", "product": products[product_id]}

# 4. PATCH - Update selected product details
@app.patch("/products/{product_id}")
def update_product(product_id: int, product: ProductUpdate):
    if product_id not in products:
        raise HTTPException(status_code=404, detail="Product not found")

    stored_product = products[product_id]
    update_data = product.model_dump(exclude_unset=True)
    stored_product.update(update_data)

    return {"message": "Updated", "product": stored_product}

# 5. DELETE - Delete a product
@app.delete("/products/{product_id}")
def delete_product(product_id: int):
    if product_id not in products:
        raise HTTPException(status_code=404, detail="Product not found")

    deleted = products.pop(product_id)
    return {"message": "Deleted", "product": deleted}
