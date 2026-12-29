from src.models.json_models import StudentCreate, ExamCreate, TestGradeCreate, SubjectCreate
from src.database.data_access_layer.exam_dal import ExamDAL
from src.database.data_access_layer.score_dal import ScoreDAL
from src.database.data_access_layer.student_dal import StudentDAL
from src.database.data_access_layer.subject_dal import SubjectDAL
from src.models.exam import Exam
from src.models.student import Student
from src.models.subject import Subject
from src.models.grade import TestGrade
import logging

logger = logging.getLogger(__name__)


def add_student(student_data: StudentCreate, students_db: StudentDAL | None):
    if students_db is not None:
        student = Student(**student_data.model_dump())
        added_student = students_db.add_student(student)
        return added_student
    return None


def delete_student(student_id: int, students_db: StudentDAL | None):
    if students_db is not None:
        students_db.delete_student_by_id(student_id)
        logger.info("student was deleted")


def change_student_grade_level(student_id: int, students_db: StudentDAL | None, new_grade_level: str):
    if students_db is not None:
        returned_student = students_db.change_student_grade_level(student_id, new_grade_level)
        if returned_student:
            logger.info("grade changed successfully")
            return returned_student
        else:
            logger.info("Couldn't change grade")
            return None
    return None


def add_subject(subject_data: SubjectCreate, subject_db: SubjectDAL | None):
    if subject_db is not None:
        subject = Subject(**subject_data.model_dump())
        added_subject = subject_db.add_subject(subject)
        return added_subject
    return None


def delete_subject(subject_id: int, subject_db: SubjectDAL | None):
    if subject_db is not None:
        subject_db.delete_subject_by_id(subject_id)
        logger.info("subject was deleted")


def add_test(test_data: ExamCreate, test_db: ExamDAL | None):
    if test_db is not None:
        test = Exam(**test_data.model_dump())
        added_test = test_db.add_exam(test)
        return added_test
    return None


def delete_test(test_name: str,test_id: int, test_db: ExamDAL | None):
    if test_db is not None:
        test_db.delete_exam_by_id(test_name, test_id)
        logger.info("exam was deleted")


def add_score(score_data: TestGradeCreate, score_db: ScoreDAL | None):
    if score_db is not None:
        score = TestGrade(**score_data.model_dump())
        added_score = score_db.add_grade(score)
        return added_score
    return None
