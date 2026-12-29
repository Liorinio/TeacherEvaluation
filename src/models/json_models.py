from datetime import date, datetime
from typing import Optional
from pydantic import BaseModel, Field, ConfigDict

class StudentBase(BaseModel):
    student_id: int = Field(..., ge=1, description="unique id of a student", examples=[12345])
    student_name: str = Field(..., min_length=2, max_length=100, examples=["David Cohen"])
    grade_level: str = Field(..., min_length=1, max_length=20, examples=['י"ב1'])
    enroll_date: datetime = Field(..., description="enroll date to the school", examples=["2026-09-01T08:00:00"])


class StudentCreate(StudentBase):
    pass


class StudentUpdate(BaseModel):
    student_name: Optional[str] = Field(None, min_length=2, max_length=100, examples=["David Cohen"])
    grade_level: Optional[str] = Field(None, min_length=1, max_length=20, examples=['י"ב1'])


class StudentResponse(StudentBase):
    model_config = ConfigDict(from_attributes=True)


class ExamBase(BaseModel):
    exam_id: int = Field(..., ge=1, examples=[101])
    subject_id: int = Field(..., ge=1, examples=[1])
    test_title: str = Field(..., min_length=2, max_length=100, examples=["Math_Bagrut_Sim1"])
    test_date: datetime = Field(..., examples=["2026-11-18T09:00:00"])


class ExamCreate(ExamBase):
    pass


class ExamUpdate(BaseModel):
    subject_id: Optional[int] = Field(None, ge=1)
    test_title: Optional[str] = Field(None, min_length=2, max_length=100)
    test_date: Optional[datetime] = None


class ExamResponse(ExamBase):
    model_config = ConfigDict(from_attributes=True)


class TestGradeBase(BaseModel):
    student_id: int = Field(..., ge=1, examples=[4001])
    exam_id: int = Field(..., ge=1, examples=[101])
    test_title: str = Field(..., min_length=2, max_length=100, examples=["Math_Bagrut_Sim1"])
    comments: str = Field(default="", max_length=500, examples=["שליטה מצוינת בחקירת פונקציות"])
    score: int = Field(..., ge=0, le=100, examples=[88])
    test_date: datetime = Field(..., examples=["2026-11-18T09:00:00"])


class TestGradeCreate(TestGradeBase):
    pass


class TestGradeUpdate(BaseModel):
    score: Optional[int] = Field(None, ge=0, le=100, examples=[92])
    comments: Optional[str] = Field(None, max_length=500, examples=["Updated after appeal"])


class TestGradeResponse(TestGradeBase):
    model_config = ConfigDict(from_attributes=True)


class SubjectBase(BaseModel):
    subject_id: int = Field(..., ge=1, description="מזהה ייחודי של המקצוע", examples=[1])
    subject_name: str = Field(..., min_length=2, max_length=100, description="שם המקצוע", examples=["Mathematics"])


class SubjectCreate(SubjectBase):
    pass


class SubjectUpdate(BaseModel):
    subject_name: Optional[str] = Field(None, min_length=2, max_length=100, examples=["Physics"])


class SubjectResponse(SubjectBase):
    model_config = ConfigDict(from_attributes=True)