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
