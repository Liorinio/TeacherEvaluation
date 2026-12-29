from sqlalchemy import delete
from sqlalchemy.orm import Session
from src.database.tables import Grade as GradeORM
from src.models.grade import TestGrade


class ScoreDAL:
    def __init__(self, db: Session):
        self.db = db

    def delete_score_by_id(self, test_name, student_id):
        existing_score = (
            self.db.query(GradeORM)
            .filter_by(test_name=test_name)
            .filter_by(student_id=student_id)
            .first()
        )

        if not existing_score:
            raise ValueError("The score is already deleted from the database")

        stmt = (delete(GradeORM).where(GradeORM.test_title == test_name)
                .where(GradeORM.student_id == student_id))
        self.db.execute(stmt)
        self.db.commit()

    def add_grade(self, grade: TestGrade) -> TestGrade:
        existing_grade = (
            self.db.query(GradeORM)
            .filter_by(student_id=grade.student_id, exam_id=grade.exam_id)
            .first()
        )

        if existing_grade:
            raise ValueError("Grade for this student and exam already exists")

        orm_grade = GradeORM(
            student_id=grade.student_id,
            exam_id=grade.exam_id,
            test_title=grade.test_title,
            comments=grade.comments,
            score=grade.score,
            test_date=grade.test_date,
        )

        self.db.add(orm_grade)
        self.db.commit()
        self.db.refresh(orm_grade)

        return TestGrade(
            student_id=orm_grade.student_id,
            exam_id=orm_grade.exam_id,
            test_title=orm_grade.test_title,
            comments=orm_grade.comments,
            score=orm_grade.score,
            test_date=orm_grade.test_date,
        )

    def get_grade_by_score_id(self, test_name, student_id):
        return self.db.query(TestGrade).filter_by(student_id=student_id).filter_by(test_name=test_name).first()

    def get_grades_by_test_name(self, test_name: str):
        return self.db.query(TestGrade).filter_by(test_name=test_name).all()

    def get_grade_by_student_id(self, student_id):
        return self.db.query(TestGrade).filter_by(student_id=student_id).all()