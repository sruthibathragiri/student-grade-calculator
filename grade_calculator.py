"""
Advanced Student Grade Calculator
A comprehensive Python program for calculating grades with multiple features.
"""

from typing import List, Dict, Tuple, Optional
from dataclasses import dataclass
from enum import Enum
import statistics


class GradeScale(Enum):
    """Enum for different grading scales."""
    STANDARD = {90: 'A', 80: 'B', 70: 'C', 60: 'D', 0: 'F'}
    ADVANCED = {95: 'A+', 90: 'A', 85: 'A-', 80: 'B+', 75: 'B', 70: 'B-', 
                60: 'C+', 50: 'C', 40: 'D', 0: 'F'}
    PERCENTAGE = {85: 'A', 70: 'B', 55: 'C', 40: 'D', 0: 'F'}


@dataclass
class Subject:
    """Represents a subject with marks and weight."""
    name: str
    marks: float
    max_marks: float = 100.0
    weight: float = 1.0

    def __post_init__(self):
        """Validate marks after initialization."""
        if not 0 <= self.marks <= self.max_marks:
            raise ValueError(f"Marks must be between 0 and {self.max_marks}")
        if self.weight <= 0:
            raise ValueError("Weight must be positive")

    def percentage(self) -> float:
        """Calculate percentage for this subject."""
        return (self.marks / self.max_marks) * 100


class Student:
    """Represents a student with multiple subjects and grades."""

    def __init__(self, student_id: str, name: str, grade_scale: GradeScale = GradeScale.STANDARD):
        """
        Initialize a student.
        
        Args:
            student_id: Unique identifier for the student
            name: Student's full name
            grade_scale: Grading scale to use
        """
        self.student_id = student_id
        self.name = name
        self.grade_scale = grade_scale
        self.subjects: List[Subject] = []

    def add_subject(self, subject: Subject) -> None:
        """Add a subject to the student's record."""
        # Check for duplicate subjects
        if any(s.name.lower() == subject.name.lower() for s in self.subjects):
            raise ValueError(f"Subject '{subject.name}' already exists")
        self.subjects.append(subject)

    def remove_subject(self, subject_name: str) -> bool:
        """Remove a subject from the student's record."""
        initial_length = len(self.subjects)
        self.subjects = [s for s in self.subjects if s.name.lower() != subject_name.lower()]
        return len(self.subjects) < initial_length

    def update_marks(self, subject_name: str, new_marks: float) -> bool:
        """Update marks for a specific subject."""
        for subject in self.subjects:
            if subject.name.lower() == subject_name.lower():
                if not 0 <= new_marks <= subject.max_marks:
                    raise ValueError(f"Marks must be between 0 and {subject.max_marks}")
                subject.marks = new_marks
                return True
        return False

    def total_marks(self) -> float:
        """Calculate total marks obtained."""
        return sum(s.marks for s in self.subjects)

    def max_total_marks(self) -> float:
        """Calculate maximum total marks possible."""
        return sum(s.max_marks for s in self.subjects)

    def overall_percentage(self) -> float:
        """Calculate overall percentage (weighted average)."""
        if not self.subjects:
            return 0.0
        
        total_weight = sum(s.weight for s in self.subjects)
        weighted_sum = sum(s.percentage() * s.weight for s in self.subjects)
        return weighted_sum / total_weight if total_weight > 0 else 0.0

    def get_grade(self) -> str:
        """Get letter grade based on overall percentage."""
        percentage = self.overall_percentage()
        grade_map = self.grade_scale.value
        
        for threshold in sorted(grade_map.keys(), reverse=True):
            if percentage >= threshold:
                return grade_map[threshold]
        return grade_map[0]

    def get_subject_grade(self, subject_name: str) -> Optional[str]:
        """Get letter grade for a specific subject."""
        for subject in self.subjects:
            if subject.name.lower() == subject_name.lower():
                grade_map = self.grade_scale.value
                percentage = subject.percentage()
                for threshold in sorted(grade_map.keys(), reverse=True):
                    if percentage >= threshold:
                        return grade_map[threshold]
                return grade_map[0]
        return None

    def get_statistics(self) -> Dict[str, float]:
        """Get statistical information about the student's performance."""
        if not self.subjects:
            return {}
        
        percentages = [s.percentage() for s in self.subjects]
        return {
            'mean': statistics.mean(percentages),
            'median': statistics.median(percentages),
            'std_dev': statistics.stdev(percentages) if len(percentages) > 1 else 0.0,
            'min': min(percentages),
            'max': max(percentages)
        }

    def get_performance_summary(self) -> Dict:
        """Get a comprehensive summary of the student's performance."""
        return {
            'student_id': self.student_id,
            'name': self.name,
            'total_subjects': len(self.subjects),
            'total_marks': self.total_marks(),
            'max_marks': self.max_total_marks(),
            'overall_percentage': round(self.overall_percentage(), 2),
            'grade': self.get_grade(),
            'statistics': self.get_statistics()
        }

    def __str__(self) -> str:
        """String representation of the student."""
        return f"Student ID: {self.student_id}, Name: {self.name}, Grade: {self.get_grade()}, Percentage: {self.overall_percentage():.2f}%"

    def __repr__(self) -> str:
        """Developer-friendly representation."""
        return f"Student(id='{self.student_id}', name='{self.name}', subjects={len(self.subjects)})"


class GradeCalculator:
    """Main calculator class for managing multiple students."""

    def __init__(self, grade_scale: GradeScale = GradeScale.STANDARD):
        """Initialize the grade calculator."""
        self.students: Dict[str, Student] = {}
        self.grade_scale = grade_scale

    def add_student(self, student: Student) -> None:
        """Add a student to the calculator."""
        if student.student_id in self.students:
            raise ValueError(f"Student with ID '{student.student_id}' already exists")
        self.students[student.student_id] = student

    def remove_student(self, student_id: str) -> bool:
        """Remove a student from the calculator."""
        if student_id in self.students:
            del self.students[student_id]
            return True
        return False

    def get_student(self, student_id: str) -> Optional[Student]:
        """Retrieve a student by ID."""
        return self.students.get(student_id)

    def get_class_statistics(self) -> Dict:
        """Get statistics for the entire class."""
        if not self.students:
            return {}
        
        all_percentages = []
        for student in self.students.values():
            all_percentages.append(student.overall_percentage())
        
        return {
            'total_students': len(self.students),
            'class_average': round(statistics.mean(all_percentages), 2),
            'highest_score': round(max(all_percentages), 2),
            'lowest_score': round(min(all_percentages), 2),
            'std_dev': round(statistics.stdev(all_percentages), 2) if len(all_percentages) > 1 else 0.0,
            'grade_distribution': self._get_grade_distribution()
        }

    def _get_grade_distribution(self) -> Dict[str, int]:
        """Calculate grade distribution in the class."""
        grades = [student.get_grade() for student in self.students.values()]
        distribution = {}
        for grade in grades:
            distribution[grade] = distribution.get(grade, 0) + 1
        return distribution

    def get_ranklist(self) -> List[Tuple[str, float, str]]:
        """Get rank list sorted by overall percentage."""
        sorted_students = sorted(
            self.students.values(),
            key=lambda s: s.overall_percentage(),
            reverse=True
        )
        return [(s.name, s.overall_percentage(), s.get_grade()) for s in sorted_students]

    def export_report(self, filename: str = "grade_report.txt") -> None:
        """Export a detailed grade report to a file."""
        with open(filename, 'w') as f:
            f.write("=" * 60 + "\n")
            f.write("GRADE REPORT\n")
            f.write("=" * 60 + "\n\n")
            
            for student_id, student in self.students.items():
                f.write(f"Student: {student.name} (ID: {student.student_id})\n")
                f.write("-" * 60 + "\n")
                
                for subject in student.subjects:
                    f.write(f"  {subject.name}: {subject.marks}/{subject.max_marks} "
                           f"({subject.percentage():.2f}%) - Grade: {student.get_subject_grade(subject.name)}\n")
                
                f.write(f"\nOverall Percentage: {student.overall_percentage():.2f}%\n")
                f.write(f"Overall Grade: {student.get_grade()}\n")
                f.write("\n")
            
            f.write("\nCLASS STATISTICS\n")
            f.write("-" * 60 + "\n")
            class_stats = self.get_class_statistics()
            for key, value in class_stats.items():
                f.write(f"{key}: {value}\n")


def interactive_mode():
    """Interactive mode for the grade calculator."""
    print("\n" + "=" * 60)
    print("ADVANCED STUDENT GRADE CALCULATOR")
    print("=" * 60 + "\n")

    # Initialize calculator
    calculator = GradeCalculator(GradeScale.STANDARD)
    
    while True:
        print("\nMain Menu:")
        print("1. Add Student")
        print("2. Add Subject to Student")
        print("3. Update Student Marks")
        print("4. View Student Details")
        print("5. View Class Rank List")
        print("6. View Class Statistics")
        print("7. Export Report")
        print("8. Exit")
        
        choice = input("\nEnter your choice (1-8): ").strip()
        
        if choice == '1':
            student_id = input("Enter Student ID: ").strip()
            name = input("Enter Student Name: ").strip()
            try:
                student = Student(student_id, name)
                calculator.add_student(student)
                print(f"✓ Student '{name}' added successfully!")
            except ValueError as e:
                print(f"✗ Error: {e}")
        
        elif choice == '2':
            student_id = input("Enter Student ID: ").strip()
            student = calculator.get_student(student_id)
            if not student:
                print("✗ Student not found!")
                continue
            
            subject_name = input("Enter Subject Name: ").strip()
            try:
                marks = float(input("Enter Marks: ").strip())
                max_marks = float(input("Enter Max Marks (default 100): ").strip() or "100")
                weight = float(input("Enter Weight (default 1.0): ").strip() or "1.0")
                
                subject = Subject(subject_name, marks, max_marks, weight)
                student.add_subject(subject)
                print(f"✓ Subject '{subject_name}' added successfully!")
            except (ValueError, TypeError) as e:
                print(f"✗ Error: {e}")
        
        elif choice == '3':
            student_id = input("Enter Student ID: ").strip()
            student = calculator.get_student(student_id)
            if not student:
                print("✗ Student not found!")
                continue
            
            subject_name = input("Enter Subject Name: ").strip()
            try:
                new_marks = float(input("Enter New Marks: ").strip())
                if student.update_marks(subject_name, new_marks):
                    print(f"✓ Marks updated successfully!")
                else:
                    print("✗ Subject not found!")
            except ValueError as e:
                print(f"✗ Error: {e}")
        
        elif choice == '4':
            student_id = input("Enter Student ID: ").strip()
            student = calculator.get_student(student_id)
            if not student:
                print("✗ Student not found!")
                continue
            
            print(f"\n{student}")
            print(f"Overall Percentage: {student.overall_percentage():.2f}%")
            print(f"\nSubjects:")
            for subject in student.subjects:
                print(f"  {subject.name}: {subject.marks}/{subject.max_marks} ({subject.percentage():.2f}%)")
        
        elif choice == '5':
            ranklist = calculator.get_ranklist()
            if not ranklist:
                print("✗ No students found!")
                continue
            
            print("\nCLASS RANK LIST")
            print("-" * 60)
            for rank, (name, percentage, grade) in enumerate(ranklist, 1):
                print(f"{rank}. {name:<30} {percentage:>6.2f}% {grade:>5}")
        
        elif choice == '6':
            stats = calculator.get_class_statistics()
            if not stats:
                print("✗ No students found!")
                continue
            
            print("\nCLASS STATISTICS")
            print("-" * 60)
            for key, value in stats.items():
                if key != 'grade_distribution':
                    print(f"{key.replace('_', ' ').title()}: {value}")
            
            print("\nGrade Distribution:")
            for grade, count in sorted(stats['grade_distribution'].items()):
                print(f"  Grade {grade}: {count} student(s)")
        
        elif choice == '7':
            filename = input("Enter filename (default: grade_report.txt): ").strip() or "grade_report.txt"
            calculator.export_report(filename)
            print(f"✓ Report exported to '{filename}'!")
        
        elif choice == '8':
            print("\nThank you for using the Grade Calculator!")
            break
        
        else:
            print("✗ Invalid choice! Please try again.")


if __name__ == "__main__":
    interactive_mode()
