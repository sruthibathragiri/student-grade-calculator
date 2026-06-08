# Advanced Student Grade Calculator

A comprehensive Python application for calculating and managing student grades with advanced features including weighted averages, statistical analysis, and class-wide reporting.

## Features

### 🎓 Core Functionality
- **Student Management**: Add, update, and remove students
- **Subject Tracking**: Track multiple subjects per student with individual marks
- **Weighted Grades**: Support for weighted averages across subjects
- **Multiple Grading Scales**: Standard, Advanced, and Percentage-based scales
- **Grade Assignment**: Automatic letter grade assignment based on performance

### 📊 Advanced Analytics
- **Statistical Analysis**: Calculate mean, median, standard deviation, min/max
- **Class Statistics**: Overall class performance metrics and grade distribution
- **Rank List**: Generate comprehensive rank lists sorted by performance
- **Performance Reports**: Export detailed reports to files

### 🔧 Object-Oriented Design
- Clean separation of concerns with dedicated classes
- Type hints for better code clarity
- Data validation and error handling
- Extensible architecture for future enhancements

## Installation

### Requirements
- Python 3.7 or higher
- No external dependencies required (uses only Python standard library)

### Setup
```bash
git clone https://github.com/sruthibathragiri/student-grade-calculator.git
cd student-grade-calculator
```

## Usage

### Interactive Mode
Run the program in interactive mode:
```bash
python grade_calculator.py
```

### Programmatic Usage

```python
from grade_calculator import Student, Subject, GradeCalculator, GradeScale

# Create a calculator
calculator = GradeCalculator(GradeScale.STANDARD)

# Add students
student1 = Student("S001", "Alice Johnson")
student2 = Student("S002", "Bob Smith")

calculator.add_student(student1)
calculator.add_student(student2)

# Add subjects with marks and weights
student1.add_subject(Subject("Math", 85, 100, weight=1.5))
student1.add_subject(Subject("English", 78, 100, weight=1.0))
student1.add_subject(Subject("Science", 92, 100, weight=1.5))

student2.add_subject(Subject("Math", 75, 100, weight=1.5))
student2.add_subject(Subject("English", 88, 100, weight=1.0))
student2.add_subject(Subject("Science", 80, 100, weight=1.5))

# Get student information
print(student1)  # Student ID: S001, Name: Alice Johnson, Grade: A, Percentage: 85.20%

# Get detailed summary
summary = student1.get_performance_summary()
print(summary)

# Get class statistics
print(calculator.get_class_statistics())

# Get rank list
print(calculator.get_ranklist())

# Export report
calculator.export_report("final_grades.txt")
```

## Classes and Methods

### `GradeScale` (Enum)
Defines different grading scales:
- **STANDARD**: A (90+), B (80+), C (70+), D (60+), F (<60)
- **ADVANCED**: A+ (95+), A (90+), A- (85+), etc.
- **PERCENTAGE**: Custom percentage-based scale

### `Subject` (Dataclass)
Represents a subject with marks.

**Attributes:**
- `name`: Subject name
- `marks`: Marks obtained
- `max_marks`: Maximum marks (default: 100)
- `weight`: Weight of the subject (default: 1.0)

**Methods:**
- `percentage()`: Returns percentage for the subject

### `Student`
Manages a single student's academic record.

**Key Methods:**
- `add_subject(subject)`: Add a subject
- `remove_subject(subject_name)`: Remove a subject
- `update_marks(subject_name, new_marks)`: Update marks
- `total_marks()`: Get total marks
- `overall_percentage()`: Get weighted average percentage
- `get_grade()`: Get letter grade
- `get_subject_grade(subject_name)`: Get grade for specific subject
- `get_statistics()`: Get statistical summary
- `get_performance_summary()`: Get comprehensive summary

### `GradeCalculator`
Manages multiple students.

**Key Methods:**
- `add_student(student)`: Add a student
- `remove_student(student_id)`: Remove a student
- `get_student(student_id)`: Retrieve a student
- `get_class_statistics()`: Get class-wide statistics
- `get_ranklist()`: Get ranked list of students
- `export_report(filename)`: Export detailed report to file

## Example Output

### Interactive Menu
```
============================================================
ADVANCED STUDENT GRADE CALCULATOR
============================================================

Main Menu:
1. Add Student
2. Add Subject to Student
3. Update Student Marks
4. View Student Details
5. View Class Rank List
6. View Class Statistics
7. Export Report
8. Exit
```

### Class Rank List
```
CLASS RANK LIST
------------------------------------------------------------
1. Alice Johnson                  85.20% A
2. Bob Smith                       81.00% B
3. Charlie Brown                   78.50% C
```

### Class Statistics
```
CLASS STATISTICS
------------------------------------------------------------
Total Students: 3
Class Average: 81.57
Highest Score: 85.20
Lowest Score: 78.50
Std Dev: 3.45

Grade Distribution:
  Grade A: 1 student(s)
  Grade B: 1 student(s)
  Grade C: 1 student(s)
```

## Advanced Features

### Weighted Averages
Subjects can have different weights to reflect their importance:
```python
student.add_subject(Subject("Math", 85, 100, weight=2.0))      # Double weight
student.add_subject(Subject("English", 78, 100, weight=1.0))   # Standard weight
```

### Statistical Analysis
Get detailed statistics for individual students:
```python
stats = student.get_statistics()
# Returns: mean, median, std_dev, min, max
```

### Grade Distribution
View how students are distributed across grades:
```python
class_stats = calculator.get_class_statistics()
print(class_stats['grade_distribution'])  # {'A': 5, 'B': 8, 'C': 3, ...}
```

## Error Handling

The program includes comprehensive error handling:
- Invalid mark ranges are rejected
- Duplicate subjects are prevented
- Non-existent students/subjects are handled gracefully
- Invalid weights are validated

## File Structure

```
student-grade-calculator/
├── grade_calculator.py      # Main program
├── example_usage.py         # Example usage scripts
├── README.md               # This file
└── requirements.txt        # Dependencies (if any)
```

## Future Enhancements

- Database integration for persistent storage
- GUI interface using tkinter or PyQt
- Attendance tracking
- Assignment and exam tracking
- Parent/student portal
- Automated email notifications
- GPA calculation
- Transcript generation

## License

This project is open source and available under the MIT License.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Author

Created by [sruthibathragiri](https://github.com/sruthibathragiri)

## Support

For issues, questions, or suggestions, please open an issue on GitHub.
