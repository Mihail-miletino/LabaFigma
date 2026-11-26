# Просто демонстрационные данные.
# В реальном проекте — SQLAlchemy/SQLModel + БД.

CATEGORIES = [
    {"id": 1, "name": "Стрижки и укладки"},
    {"id": 2, "name": "Маникюр и педикюр"},
    {"id": 3, "name": "Брови и ресницы"},
    {"id": 4, "name": "Спа-процедуры"},
]

SERVICES = [
    # category_id — к какой категории относится услуга
    {"id": 1, "name": "Женская стрижка", "category_id": 1},
    {"id": 2, "name": "Мужская стрижка", "category_id": 1},
    {"id": 3, "name": "Укладка", "category_id": 1},
    {"id": 4, "name": "Окрашивание", "category_id": 1},
    {"id": 5, "name": "Детская стрижка", "category_id": 1},

    {"id": 6, "name": "Маникюр классический", "category_id": 2},
    {"id": 7, "name": "Маникюр аппаратный", "category_id": 2},
    {"id": 8, "name": "Педикюр", "category_id": 2},
    {"id": 9, "name": "Гель-лак", "category_id": 2},
    {"id": 10, "name": "Наращивание ногтей", "category_id": 2},

    {"id": 11, "name": "Коррекция бровей", "category_id": 3},
    {"id": 12, "name": "Окрашивание бровей", "category_id": 3},
    {"id": 13, "name": "Наращивание ресниц", "category_id": 3},
    {"id": 14, "name": "Ламинирование ресниц", "category_id": 3},

    {"id": 15, "name": "Массаж лица", "category_id": 4},
    {"id": 16, "name": "Обёртывание", "category_id": 4},
    {"id": 17, "name": "Пилинг", "category_id": 4},
    {"id": 18, "name": "Уход за кожей", "category_id": 4},
]
