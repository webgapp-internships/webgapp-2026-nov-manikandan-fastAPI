from sqlalchemy import Column, Integer, String
from database import Base

class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(120), nullable=False)
    course = Column(String(80), nullable=False)
    email = Column(String(120), unique=True, nullable=False)
