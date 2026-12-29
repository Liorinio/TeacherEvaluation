from datetime import datetime
from sqlalchemy import DateTime, ForeignKey
from sqlalchemy import String, Integer
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from src.database.database_connection import engine

connection = engine.connect()


class Base(DeclarativeBase):
    pass

class Student(Base):
    __tablename__ = "students"

    student_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    student_name: Mapped[str] = mapped_column(String, nullable=False)
    grade_level: Mapped[str] = mapped_column(String, nullable=False)
    enroll_date: Mapped[datetime] = mapped_column(DateTime, nullable=False)


class Subject(Base):
    __tablename__ = "subjects"

    subject_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    subject_name: Mapped[str] = mapped_column(String, nullable=False)


class Exam(Base):
    __tablename__ = "exams"

    exam_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    subject_id: Mapped[int] = mapped_column(Integer, ForeignKey("subjects.subject_id"), nullable=False)
    test_title: Mapped[str] = mapped_column(String, nullable=False)
    test_date: Mapped[datetime] = mapped_column(DateTime, nullable=False)

class Grade(Base):
    __tablename__ = "grades"

    student_id: Mapped[int] = mapped_column(Integer, ForeignKey("students.student_id"), nullable=False, primary_key=True)
    exam_id: Mapped[int] = mapped_column(Integer, ForeignKey("exams.exam_id"), nullable=False, primary_key=True)
    test_title: Mapped[str] = mapped_column(String, nullable=False)
    comments: Mapped[str] = mapped_column(String, nullable=False)
    score: Mapped[int] = mapped_column(Integer, nullable=False)
    test_date: Mapped[datetime] = mapped_column(DateTime, nullable=False)

Base.metadata.create_all(engine)
