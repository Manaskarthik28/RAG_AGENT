from sqlalchemy.orm import DeclarativeBase, sessionmaker, mapped_column, Mapped
from sqlalchemy import String, Integer, Uuid, create_engine
import uuid
from config.config import DATABASE_URL

class Base(DeclarativeBase):
    pass

class Users(Base):
    __tablename__ = "users_table"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    user_id: Mapped[uuid.uuid4] = mapped_column(Uuid, nullable=False)
    email: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)
    password: Mapped[str] = mapped_column(String(300), nullable=False)
    role: Mapped[str] = mapped_column(String(20))

engine = create_engine(DATABASE_URL, echo=True)
DBSession = sessionmaker(bind=engine)
