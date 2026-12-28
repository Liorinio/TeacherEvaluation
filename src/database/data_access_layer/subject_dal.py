from sqlalchemy import delete
from sqlalchemy.orm import Session
from src.database.tables import Subject as SubjectORM
from src.models.subject import Subject


class SubjectDAL:
    def __init__(self, db: Session):
        self.db = db

    def delete_subject_by_id(self, subject_id: int) -> None:
        existing_subject = (
            self.db.query(SubjectORM)
            .filter_by(subject_id=subject_id)
            .first()
        )

        if not existing_subject:
            raise ValueError("The subject is already deleted from the database")

        stmt = delete(SubjectORM).where(SubjectORM.subject_id == subject_id)
        self.db.execute(stmt)
        self.db.commit()

    def add_subject(self, subject: Subject) -> Subject:
        existing_subject = (
            self.db.query(SubjectORM)
            .filter_by(subject_id=subject.get_subject_id())
            .first()
        )

        if existing_subject:
            raise ValueError("The subject is already in the data-storage")

        orm_subject = SubjectORM(
            subject_id=subject.get_subject_id(),
            subject_name=subject.get_subject_name(),
        )

        self.db.add(orm_subject)
        self.db.commit()
        self.db.refresh(orm_subject)

        return Subject(
            subject_id=orm_subject.subject_id,
            subject_name=orm_subject.subject_name,
        )

    def get_subject_by_name(self, subject_name: str) -> Subject | None:
        orm_subject = (
            self.db.query(SubjectORM)
            .filter_by(subject_name=subject_name)
            .first()
        )

        if orm_subject is None:
            return None

        return Subject(
            subject_id=orm_subject.subject_id,
            subject_name=orm_subject.subject_name,
        )