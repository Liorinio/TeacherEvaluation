from sqlalchemy import delete
from sqlalchemy.orm import Session
from src.database.tables import Exam as ExamORM
from src.models.exam import Exam


class ExamDAL:
    def __init__(self, db: Session):
        self.db = db

    def delete_exam_by_id(self, test_title, test_id):
        existing_subject = (
            self.db.query(ExamORM)
            .filter_by(test_title=test_title)
            .filter_by(test_id=test_id)
            .first()
        )

        if not existing_subject:
            raise ValueError("The student is already deleted from the database")

        stmt = delete(ExamORM).where(Exam.test_title==test_title).where(Exam.exam_id == test_id)
        self.db.execute(stmt)
        self.db.commit()

    def add_exam(self, exam: Exam):
        existing_subject = (
            self.db.query(ExamORM)
            .filter_by(test_title=exam.test_title)
            .first()
        )

        if existing_subject:
            raise ValueError("The exam is already in the data-storage")

        orm_exam = ExamORM(
            exam_id=exam.get_test_id(),
            subject_id=exam.get_subject_id(),
            test_title=exam.get_test_title(),
            test_date=exam.get_test_date()
        )

        self.db.add(orm_exam)
        self.db.commit()
        self.db.refresh(orm_exam)

        return Exam(
            exam_id=orm_exam.exam_id,
            subject_id=orm_exam.subject_id,
            test_title=orm_exam.test_title,
            test_date=orm_exam.test_date
        )

    def get_exam_by_name(self, exam_name: str):
        return self.db.query(Exam).filter_by(test_title=exam_name).first()



