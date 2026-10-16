from sortedcontainers import SortedSet, SortedKeyList

class College:
    def __init__(self):
        self._students = SortedSet()
        self._students_by_score = SortedKeyList(key=lambda student: (student.score, student.id))

    def add_student(self, student):
        if student in self._students:
            raise ValueError(f"Student with ID {student.id} already exists in the college.")
        self._students.add(student)
        self._students_by_score.add(student)
        return student

    def remove_student(self, student):
        if student not in self._students:
            raise ValueError(f"Student with ID {student.id} does not exist in the college.")
        self._students.remove(student)
        self._students_by_score.remove(student)
        return student

    def get_students_by_id(self):
        return list(self._students)

    def get_students_by_score(self):
        return list(self._students_by_score)

    def get_students_by_scores_between(self, min_score, max_score):
        start_index = self._students_by_score.bisect_left((min_score, 0))
        end_index = self._students_by_score.bisect_right((max_score, float('inf')))
        return list(self._students_by_score[start_index:end_index])