import json
import os
from typing import List, Optional, Dict, Any
from models import Student

class StudentManager:
    """
    Handles operations related to student data management.
    Includes adding, retrieving, updating, deleting, and calculating statistics.
    """
    def __init__(self, data_file: str = 'data.json'):
        self.data_file = data_file
        self.students: Dict[str, Student] = {}
        self.load_data()

    def load_data(self) -> None:
        """Loads student data from the JSON file into memory."""
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r') as f:
                    data = json.load(f)
                    for item in data:
                        student = Student.from_dict(item)
                        self.students[student.student_id] = student
            except (json.JSONDecodeError, IOError) as e:
                print(f"Warning: Could not load data properly. Starting fresh. Error: {e}")
                self.students = {}

    def save_data(self) -> None:
        """Saves current student data from memory to the JSON file."""
        try:
            with open(self.data_file, 'w') as f:
                json.dump([s.to_dict() for s in self.students.values()], f, indent=4)
        except IOError as e:
            print(f"Error saving data: {e}")

    def add_student(self, student: Student) -> bool:
        """Adds a new student if the ID is unique."""
        if student.student_id in self.students:
            raise ValueError(f"Student with ID '{student.student_id}' already exists.")
        
        self.students[student.student_id] = student
        self.save_data()
        return True

    def get_all_students(self) -> List[Student]:
        """Returns a list of all students."""
        return list(self.students.values())

    def search_students(self, query: str) -> List[Student]:
        """Searches for students by exact ID or partial name match."""
        query = query.strip().lower()
        results = []
        for student in self.students.values():
            if query == student.student_id.lower() or query in student.name.lower():
                results.append(student)
        return results

    def update_student(self, student_id: str, name: str = None, age: int = None, course: str = None, marks: float = None) -> bool:
        """Updates attributes of an existing student."""
        if student_id not in self.students:
            raise ValueError(f"Student with ID '{student_id}' not found.")
        
        student = self.students[student_id]
        if name is not None:
            student.name = name
        if age is not None:
            student.age = age
        if course is not None:
            student.course = course
        if marks is not None:
            student.marks = marks
            
        self.save_data()
        return True

    def delete_student(self, student_id: str) -> bool:
        """Deletes a student by ID."""
        if student_id in self.students:
            del self.students[student_id]
            self.save_data()
            return True
        return False

    def sort_students(self, by: str = 'name', reverse: bool = False) -> List[Student]:
        """Sorts students by 'name' or 'marks'."""
        students_list = self.get_all_students()
        if by == 'name':
            students_list.sort(key=lambda s: s.name.lower(), reverse=reverse)
        elif by == 'marks':
            students_list.sort(key=lambda s: s.marks, reverse=reverse)
        else:
            raise ValueError("Can only sort by 'name' or 'marks'.")
        return students_list

    def get_statistics(self) -> Optional[Dict[str, Any]]:
        """Calculates basic statistics like total students, average marks, and top student."""
        if not self.students:
            return None
            
        students_list = self.get_all_students()
        total_students = len(students_list)
        marks = [s.marks for s in students_list]
        average_marks = sum(marks) / total_students
        top_student = max(students_list, key=lambda s: s.marks)
        
        return {
            "total_students": total_students,
            "average_marks": average_marks,
            "top_student": top_student
        }
