from pydantic import BaseModel, Field


class MasterOut(BaseModel):
    id: int
    name: str
    specialization: str

    class Config:
        from_attributes = True # Позволяет Pydantic читать данные из SQLAlchemy объектов


class ServiceCreate(BaseModel):
    categoryId: int
    title: str = Field(
        min_length=1,
        max_length=100,
        description="Название услуги (не пустое, до 100 символов)"
    )
    desc: str = Field(
        min_length=1,
        max_length=100,
        description="Описание услуги (не пустое, до 100 символов)"
    )
    # Продолжительность в минутах: от 30 до 180 (3 часа)
    duration: int = Field(
        ge=30,
        le=180,
        description="Продолжительность в минутах (от 30 до 180)"
    )
    # Стоимость: строго больше 0
    price: float = Field(
        gt=0,
        description="Стоимость услуги (строго больше 0)"
    )
