from fastapi import FastAPI
from typing import List, Dict

app = FastAPI()

# Dummy data for products
productos = [
    {
        "name": "Producto 1",
        "quantity": 10,
        "ingreso_date": "2023-01-01",
        "min_stock": 5,
        "max_stock": 20
    },
    {
        "name": "Producto 2",
        "quantity": 25,
        "ingreso_date": "2023-02-01",
        "min_stock": 10,
        "max_stock": 30
    },
    {
        "name": "Producto 3",
        "quantity": 5,
        "ingreso_date": "2023-03-01",
        "min_stock": 2,
        "max_stock": 15
    }
]

@app.get("/productos/")
def get_productos(limit: int = 20, offset: int = 0) -> Dict[str, List[Dict]]:
    start = offset
    end = offset + limit
    return {"productos": productos[start:end]}