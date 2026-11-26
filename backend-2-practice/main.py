from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from database import CATEGORIES, SERVICES
from schemas import CategoryOut

app = FastAPI(title="Salon API")

# Чтобы React с Vite (localhost:5173) мог обращаться к API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


def count_services(category_id: int) -> int:
    return sum(1 for s in SERVICES if s["category_id"] == category_id)


@app.get("/categories", response_model=list[CategoryOut])
def get_categories():
    return [
        {
            "id": c["id"],
            "name": c["name"],
            "servicesCount": count_services(c["id"]),
        }
        for c in CATEGORIES
    ]


@app.get("/categories/{category_id}", response_model=CategoryOut)
def get_category(category_id: int):
    category = next((c for c in CATEGORIES if c["id"] == category_id), None)
    if category is None:
        # 404 с текстом "Category not found"
        raise HTTPException(status_code=404, detail="Category not found")
    return {
        "id": category["id"],
        "name": category["name"],
        "servicesCount": count_services(category["id"]),
    }
