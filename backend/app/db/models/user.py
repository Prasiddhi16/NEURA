# app/db/models/user.py
import uuid
from sqlalchemy import String, CheckConstraint
from sqlalchemy.orm import Mapped, mapped_column
from app.db.session import Base

class User(Base):
    _tablename_="users"
    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    name: Mapped[str] = mapped_column(String(100))
    email: Mapped[str] = mapped_column(String(255), unique=True, index =True)
    password_hash: Mapped[str] = mapped_column(String(255))
    role: Mapped[str] = mapped_column(String(10), CheckConstraint("role IN ('student', 'teacher')"), default="student") #student| teacher
    created_at: Mapped[str] = mapped_column()