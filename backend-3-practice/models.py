from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column
from database import Base, engine

class Master(Base):
    __tablename__ = "masters"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String(50), nullable=False)
    specialization: Mapped[str] = mapped_column(String(50), nullable=False)

# Создаём таблицу в БД при запуске приложения
# (В реальном проекте для этого используют Alembic, но для задания сойдет и так)
Base.metadata.create_all(bind=engine)
