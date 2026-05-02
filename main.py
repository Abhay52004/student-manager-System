import sys
from models import Student
from manager import StudentManager

def print_header(title: str):
    """Utility to print section headers."""
    print("\n" + "=" * 50)
    print(title.center(50))
    print("=" * 50)

def print_student_list(students):
    """Utility to print a list of students formatted."""
    if not students:
        print("No students found.")
        return
    print("-" * 65)
    print(f"{'ID':<10} | {'Name':<20} | {'Age':<5} | {'Course':<15} | {'Marks':<5}")
    print("-" * 65)
    for s in students:
        print(f"{s.student_id:<10} | {s.name:<20} | {s.age:<5} | {s.course:<15} | {s.marks:<5.2f}")
    print("-" * 65)

def get_valid_string(prompt: str, allow_empty: bool = False) -> str:
    """Gets a valid non-empty string from user input."""
    while True:
        value = input(prompt).strip()
        if not value and not allow_empty:
            print("Error: Input cannot be empty. Please try again.")
        else:
            return value

def get_valid_number(prompt: str, type_func, allow_empty: bool = False):
    """Gets a valid number (int/float) from user input."""
    while True:
        value_str = input(prompt).strip()
        if not value_str and allow_empty:
            return None
        try:
            value = type_func(value_str)
            if value < 0:
                print("Error: Value cannot be negative.")
                continue
            return value
        except ValueError:
            print(f"Error: Invalid input. Please enter a valid {type_func.__name__}.")

def add_student_flow(manager: StudentManager):
    print_header("ADD NEW STUDENT")
    student_id = get_valid_string("Enter Student ID: ")
    name = get_valid_string("Enter Name: ")
    age = get_valid_number("Enter Age: ", int)
    course = get_valid_string("Enter Course: ")
    marks = get_valid_number("Enter Marks: ", float)

    try:
        student = Student(student_id, name, age, course, marks)
        manager.add_student(student)
        print("\nSuccess: Student added successfully!")
    except ValueError as e:
        print(f"\nError: {e}")

def view_all_flow(manager: StudentManager):
    print_header("ALL STUDENTS")
    students = manager.get_all_students()
    print_student_list(students)

def search_flow(manager: StudentManager):
    print_header("SEARCH STUDENT")
    query = get_valid_string("Enter Student ID or Name to search: ")
    results = manager.search_students(query)
    print(f"\nSearch results for '{query}':")
    print_student_list(results)

def update_flow(manager: StudentManager):
    print_header("UPDATE STUDENT")
    student_id = get_valid_string("Enter Student ID to update: ")
    
    # Check if student exists
    results = manager.search_students(student_id)
    student_exists = any(s.student_id == student_id for s in results)
    
    if not student_exists:
        print(f"\nError: Student with ID '{student_id}' not found.")
        return

    print("\nEnter new details (leave blank to keep current value):")
    name = get_valid_string("New Name: ", allow_empty=True)
    age = get_valid_number("New Age: ", int, allow_empty=True)
    course = get_valid_string("New Course: ", allow_empty=True)
    marks = get_valid_number("New Marks: ", float, allow_empty=True)

    # Convert empty strings to None for the manager
    name = name if name else None
    course = course if course else None

    try:
        manager.update_student(student_id, name=name, age=age, course=course, marks=marks)
        print("\nSuccess: Student updated successfully!")
    except ValueError as e:
        print(f"\nError: {e}")

def delete_flow(manager: StudentManager):
    print_header("DELETE STUDENT")
    student_id = get_valid_string("Enter Student ID to delete: ")
    
    confirm = get_valid_string(f"Are you sure you want to delete student '{student_id}'? (y/n): ").lower()
    if confirm == 'y':
        if manager.delete_student(student_id):
            print("\nSuccess: Student deleted successfully!")
        else:
            print(f"\nError: Student with ID '{student_id}' not found.")
    else:
        print("\nDeletion cancelled.")

def sort_flow(manager: StudentManager):
    print_header("SORT STUDENTS")
    print("1. Sort by Name")
    print("2. Sort by Marks (Descending)")
    choice = get_valid_string("Select option (1-2): ")
    
    if choice == '1':
        students = manager.sort_students(by='name')
        print_student_list(students)
    elif choice == '2':
        students = manager.sort_students(by='marks', reverse=True)
        print_student_list(students)
    else:
        print("\nError: Invalid choice.")

def stats_flow(manager: StudentManager):
    print_header("STATISTICS")
    stats = manager.get_statistics()
    if stats:
        print(f"Total Students : {stats['total_students']}")
        print(f"Average Marks  : {stats['average_marks']:.2f}")
        print("\n--- Top Student ---")
        print(stats['top_student'])
    else:
        print("No data available to calculate statistics.")

def main():
    manager = StudentManager(data_file='data.json')
    
    while True:
        print_header("STUDENT MANAGEMENT SYSTEM")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Sort Students")
        print("7. View Statistics")
        print("8. Exit")
        
        choice = input("\nEnter your choice (1-8): ").strip()
        
        if choice == '1':
            add_student_flow(manager)
        elif choice == '2':
            view_all_flow(manager)
        elif choice == '3':
            search_flow(manager)
        elif choice == '4':
            update_flow(manager)
        elif choice == '5':
            delete_flow(manager)
        elif choice == '6':
            sort_flow(manager)
        elif choice == '7':
            stats_flow(manager)
        elif choice == '8':
            print("\nExiting Student Management System. Goodbye!")
            sys.exit(0)
        else:
            print("\nError: Invalid choice. Please enter a number between 1 and 8.")

if __name__ == "__main__":
    main()
