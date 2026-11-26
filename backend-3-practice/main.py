from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import Optional

from database import get_db
from models import Master
from schemas import MasterOut

app = FastAPI(title="Salon Masters API")


# 1. GET /masters — получить список всех мастеров
@app.get("/masters", response_model=list[MasterOut])
def get_masters(db: Session = Depends(get_db)):
    # В SQLAlchemy 2.0 используем метод scalars().all() для получения списка объектов
    masters = db.query(Master).all()
    return masters


# 2. GET /masters?specialization=... — фильтрация по специализации
@app.get("/masters", response_model=list[MasterOut])
def get_masters_by_specialization(
        specialization: Optional[str] = None,
        db: Session = Depends(get_db)
):
    query = db.query(Master)

    # Если параметр передан в URL (query param), добавляем фильтр в SQL-запрос
    if specialization:
        query = query.filter(Master.specialization == specialization)

    return query.all()


# 3. GET /masters/{master_id} — получить одного мастера по ID
@app.get("/masters/{master_id}", response_model=MasterOut)
def get_master(master_id: int, db: Session = Depends(get_db)):
    master = db.get(Master, master_id)
    if master is None:
        raise HTTPException(status_code=404, detail="Master not found")
    return master
