from database import SessionLocal
from models import Master

def seed_db():
    db = SessionLocal()
    # Проверяем, пустая ли таблица
    if db.query(Master).count() == 0:
        masters = [
            Master(name="Анна", specialization="Парикмахер"),
            Master(name="Мария", specialization="Визажист")
        ]
        db.add_all(masters)
        db.commit()
        print("База данных успешно заполнена!")
    else:
        print("База уже содержит данные.")
    db.close()

if __name__ == "__main__":
    seed_db()
