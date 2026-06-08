from enum import Enum
class GradeScale(Enum):
    STANDARD = 1
class Subject:
    def __init__(self, name, marks, total_marks, weight=1.0):
        self.name = name
        self.marks = marks
        self.total_marks = total_marks
        self.weight = weight
    def percentage(self):
        return (self.marks / self.total_marks) * 100
class Student:
    def __init__(self, student_id, name):
        self.student_id = student_id
        self.name = name
        self.subjects = []
    def add_subject(self, subject):
        self.subjects.append(subject)
    def get_percentage(self):
        total_weighted = 0
        total_weights = 0
        for subject in self.subjects:
            total_weighted += subject.percentage() * subject.weight
            total_weights += subject.weight
        if total_weights == 0:
            return 0
        return total_weighted / total_weights
    def get_grade(self):
        percentage = self.get_percentage()
        if percentage >= 90:
            return "A+"
        elif percentage >= 80:
            return "A"
        elif percentage >= 70:
            return "B"
        elif percentage >= 60:
            return "C"
        elif percentage >= 50:
            return "D"
        else:
            return "F"
    def get_performance_summary(self):
        return {
            "Student ID": self.student_id,
            "Name": self.name,
            "Percentage": round(self.get_percentage(), 2),
            "Grade": self.get_grade()
        }
    def __str__(self):
        return (f"Student ID: {self.student_id}, "
                f"Name: {self.name}, "
                f"Grade: {self.get_grade()}, "
                f"Percentage: {self.get_percentage():.2f}%")
class GradeCalculator:
    def __init__(self, grade_scale):
        self.grade_scale = grade_scale
        self.students = []
    def add_student(self, student):
        self.students.append(student)
    def get_class_statistics(self):
        if not self.students:
            return "No students available."
        percentages = [s.get_percentage() for s in self.students]
        return {
            "Average": round(sum(percentages) / len(percentages), 2),
            "Highest": round(max(percentages), 2),
            "Lowest": round(min(percentages), 2)
        }
    def get_ranklist(self):
        ranked = sorted(
            self.students,
            key=lambda s: s.get_percentage(),
            reverse=True
        )
        result = []
        for rank, student in enumerate(ranked, start=1):
            result.append(
                f"{rank}. {student.name} - {student.get_percentage():.2f}%"
            )
        return result
    def export_report(self, filename):
        with open(filename, "w") as file:
            for student in self.students:
                file.write(str(student) + "\n")
        print(f"Report exported to {filename}")
