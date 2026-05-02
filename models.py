class Student:
    """
    Represents a single student entity.
    Encapsulates student attributes and provides serialization methods.
    """
    def __init__(self, student_id: str, name: str, age: int, course: str, marks: float):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.course = course
        self.marks = marks

    def to_dict(self) -> dict:
        """Converts the student object to a dictionary for JSON serialization."""
        return {
            "student_id": self.student_id,
            "name": self.name,
            "age": self.age,
            "course": self.course,
            "marks": self.marks
        }

    @classmethod
    def from_dict(cls, data: dict) -> 'Student':
        """Creates a Student object from a dictionary representation."""
        return cls(
            student_id=data.get("student_id", ""),
            name=data.get("name", ""),
            age=data.get("age", 0),
            course=data.get("course", ""),
            marks=data.get("marks", 0.0)
        )

    def __str__(self) -> str:
        """Returns a string representation of the student."""
        return f"ID: {self.student_id} | Name: {self.name} | Age: {self.age} | Course: {self.course} | Marks: {self.marks:.2f}"
