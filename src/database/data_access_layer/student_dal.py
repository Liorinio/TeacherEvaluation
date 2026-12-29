from sqlalchemy import delete
from sqlalchemy.orm import Session
from src.database.tables import Student as StudentORM
from src.models.student import Student

class StudentDAL:
    def __init__(self, db: Session):
        self.db = db

    def get_student_by_id(self, student_id: int):
        return self.db.query(StudentORM).filter_by(student_id=student_id).first()

    def get_student_by_name(self, student_name: int):
        return self.db.query(StudentORM).filter_by(student_name=student_name).first()

    def delete_student_by_id(self, student_id):
        existing_student = (
            self.db.query(StudentORM)
            .filter_by(student_id=student_id)
            .first()
        )

        if not existing_student:
            raise ValueError("The student is already deleted from the database")

        stmt = delete(StudentORM).where(Student.student_id == student_id)
        self.db.execute(stmt)
        self.db.commit()

    def add_student(self, student: Student):
        existing_student = (
            self.db.query(StudentORM)
            .filter_by(student_id=student.student_id)
            .first()
        )

        if existing_student:
            raise ValueError("The student is already in the database")

        orm_student = StudentORM(
            student_id=student.get_student_id(),
            student_name=student.get_name(),
            grade_level=student.get_student_grade_level(),
            enroll_date=student.get_enroll_date()
        )

        self.db.add(orm_student)
        self.db.commit()
        self.db.refresh(orm_student)

        return Student(
            student_id=orm_student.student_id,
            student_name=orm_student.student_name,
            grade_level=orm_student.grade_level,
            enroll_date=orm_student.enroll_date
        )

    def get_students_by_class(self, grade_level: str):
        return self.db.query(StudentORM).filter_by(grade_level=grade_level).all()

    def change_student_grade_level(self, student_id: int, new_grade_level: str):
        orm_student = (
            self.db.query(StudentORM)
            .filter_by(student_id=student_id)
            .first()
        )

        if not orm_student:
            raise ValueError("The student isn't in the database")

        orm_student.grade_level = new_grade_level
        self.db.commit()
        self.db.refresh(orm_student)
        return Student(
            student_id=orm_student.student_id,
            student_name=orm_student.student_name,
            grade_level=orm_student.grade_level,
            enroll_date=orm_student.enroll_date,
        )
