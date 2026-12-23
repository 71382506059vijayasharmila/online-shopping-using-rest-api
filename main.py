
from fastapi import FastAPI

app = FastAPI()

products = [
    {
        "id": 1,
        "name": "Laptop",
        "price": 45000,
        "category": "Electronics"
    },
    {
        "id": 2,
        "name": "Mobile",
        "price": 15000,
        "category": "Electronics"
    },
    {
        "id": 3,
        "name": "Watch",
        "price": 2000,
        "category": "Accessories"
    }
]

@app.get("/")
def home():
    return {"message": "Online Shopping API is working!"}


@app.get("/products")
def get_products():
    return {
        "message": "Products retrieved successfully",
        "products": products
    }

@app.get("/products/search")
def search_products(name: str):
    results = [
        product for product in products
        if name.lower() in product["name"].lower()
    ]

    return {
        "message": "Search completed successfully",
        "products": results
    }

@app.post("/products")
def add_product(product: dict):

    new_product = {
        "id": len(products) + 1,
        "name": product["name"],
        "price": product["price"],
        "category": product["category"]
    }

    products.append(new_product)

    return {
        "message": "Product added successfully",
        "product": new_product
    }
