from datetime import datetime


class TestGrade:
    student_id: int
    test_title: str
    exam_id: int
    score: int
    comments: str
    test_date: datetime

    def __init__(self, student_id: int, test_title: str, score: int, comments: str, test_date: datetime, exam_id: int):
        self.student_id = student_id
        self.test_title = test_title
        self.update_evaluation(score, comments)
        self.test_date = test_date
        self.exam_id = exam_id

    def get_test_name(self) -> str:
        return self.test_title

    def get_student_id(self) -> int:
        return self.student_id

    def get_comments(self):
        return self.comments

    def get_test_date(self):
        return self.test_date

    def __set_score__(self, score: int):
        self.score = max(0, min(score, 100))

    def __set_comments__(self, comments: str):
        self.comments = comments

    def update_evaluation(self, score: int, comments: str):
       self.__set_score__(score)
       if score > 100:
           self.__set_comments__(f"{score - 100} points bonus\n" + comments)
       else:
           self.__set_comments__(comments)

    def get_score(self):
        return self.score

    def __str__(self) -> str:
        return (
                f"student id: {self.student_id}, "
                f"test title: {self.test_title}, "
                f"exam id: {self.exam_id}, "
                f"score: {self.score}, "
                f"comments: {self.comments}, "
                f"test date: {self.test_date}"
                )



