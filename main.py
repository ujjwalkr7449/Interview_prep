from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
app = FastAPI()
products = {}


class Product(BaseModel):
    name: str
    price: float
    category: str
@app.get("/")
def home():
    return {"message": "Product API Running"}
@app.post("/products/{product_id}")
def create_product(product_id: int, product: Product):
    if product_id in products:
        raise HTTPException(400, "Product already exists")

    products[product_id] = product.model_dump()

    return {
        "message": "Product created",
        "product": products[product_id]
    }
@app.get("/products")
def get_products():
    return products

@app.get(""/products/{product_id}"")
def get_product(product_id: int):
    if product_id not in products:
        raise HTTPException(404, "Product not found")

    return products[product_id]

@app.delete("/products/{product_id}")
def delete_product(product_id: int):
    if product_id not in products:
        raise HTTPException(404, "Product not found")
    del products[product_id]
    return {"message": "Product deleted"}
