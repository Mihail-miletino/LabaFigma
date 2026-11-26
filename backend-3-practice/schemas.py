from pydantic import BaseModel

class MasterOut(BaseModel):
    id: int
    name: str
    specialization: str

    class Config:
        from_attributes = True # Позволяет Pydantic читать данные из SQLAlchemy объектов
