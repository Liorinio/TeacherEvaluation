from datetime import datetime


class Exam:
    exam_id: int
    subject_id: int
    test_title: str
    test_date: datetime

    def __init__(self, test_id: int, subject_id: int, test_title: str, test_date: datetime):
        self.exam_id = test_id
        self.subject_id = subject_id
        self.test_title = test_title
        self.test_date = test_date

    def get_subject_id(self):
        return self.subject_id

    def get_test_id(self):
        return self.exam_id

    def get_test_title(self):
        return self.test_title

    def get_test_date(self):
        return self.test_date

    def set_test_title(self, title: str):
        self.test_title = title

    def __str__(self) -> str:
        return (
                f"test id: {self.exam_id}, "
                f"subject id: {self.subject_id}, "
                f"test title: {self.test_title}, "
                f"test date: {self.test_date}"
                )