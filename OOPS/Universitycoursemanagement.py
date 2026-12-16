"""
OOPS IN PYTHON — SINGLE FILE PRACTICE PROJECT
=============================================
Project idea:
    A small University Course Management System.
This one file demonstrates the four pillars of OOP:
    1. Encapsulation
    2. Abstraction
    3. Inheritance
    4. Polymorphism
It also demonstrates commonly used Python decorators:
    @property, @setter, @classmethod, @staticmethod, @abstractmethod,
    and a custom decorator (@log_call).
Run:
    python oops_project.py
Note:
    The comments intentionally explain WHY we do something, not just WHAT
    the syntax means. Try changing the demo at the bottom and observe output.
"""

from abc import ABC, abstractmethod
from functools import wraps
from datetime import datetime


# ============================================================
# A COMMON PYTHON DECORATOR (CUSTOM DECORATOR)
# ============================================================

def log_call(func):
    """
    A decorator that prints a message before and after a method runs.

    A decorator takes a function and returns another function.
    @log_call is roughly equivalent to:
        some_method = log_call(some_method)

    wraps(func) preserves the original function's name and documentation.
    """
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"[LOG] Calling {func.__name__}()")
        result = func(*args, **kwargs)
        print(f"[LOG] Finished {func.__name__}()")
        return result

    return wrapper


# ============================================================
# ABSTRACTION
# ============================================================

class Person(ABC):
    """
    Abstract class:
    Person gives every person common data, but it forces child classes
    to define their own get_role() method.

    We don't want to create a generic Person object directly.
    We want concrete objects such as Student or Instructor.
    """

    def __init__(self, name, age):
        self.name = name
        self.age = age

    @abstractmethod
    def get_role(self):
        # Child classes MUST implement this method.
        pass

    def introduce(self):
        # This is a normal method inside an abstract class.
        print(f"Hi, I am {self.name}, and I am {self.age} years old.")


# ============================================================
# INHERITANCE + ENCAPSULATION
# ============================================================

class Student(Person):
    """
    Student inherits name, age, and introduce() from Person.

    Encapsulation:
    _ marks an attribute as intended for internal use by convention.
    __ marks an attribute for name mangling, making accidental access
    from outside the class harder (it is not strict security).
    """

    total_students = 0  # Class variable: shared by all Student objects.

    def __init__(self, name, age, roll_no, marks):
        super().__init__(name, age)  # Reuse Person's constructor.
        self.roll_no = roll_no
        self.__marks = 0              # Private-by-name-mangling attribute.
        self.marks = marks            # Goes through the property setter.
        self._courses = []            # Internal-use list by convention.
        Student.total_students += 1

    # ---------- @property ----------
    @property
    def marks(self):
        # Lets us read marks using student.marks instead of student.get_marks().
        return self.__marks

    # ---------- @marks.setter ----------
    @marks.setter
    def marks(self, value):
        # Validation happens in one place, so invalid marks cannot be set
        # through the public student.marks interface.
        if not isinstance(value, (int, float)):
            raise TypeError("Marks must be a number.")
        if value < 0 or value > 100:
            raise ValueError("Marks must be between 0 and 100.")
        self.__marks = value

    @property
    def courses(self):
        # Return a copy so external code cannot directly modify our internal list.
        return self._courses.copy()

    @log_call
    def enroll(self, course):
        if course in self._courses:
            print(f"{self.name} is already enrolled in {course.name}.")
            return

        self._courses.append(course)
        course.add_student(self)
        print(f"{self.name} enrolled in {course.name}.")

    def get_role(self):
        # Implementation required by the abstract Person class.
        return "Student"

    def show_details(self):
        print(
            f"Role: {self.get_role()} | Name: {self.name} | "
            f"Roll No: {self.roll_no} | Marks: {self.marks}"
        )

    # ---------- @classmethod ----------
    @classmethod
    def from_string(cls, data):
        """
        Alternative constructor.
        Example input: "Aman,20,CS101,91"
        cls refers to the class (Student), not to one particular object.
        """
        name, age, roll_no, marks = data.split(",")
        return cls(name, int(age), roll_no, float(marks))

    # ---------- @staticmethod ----------
    @staticmethod
    def is_pass(marks):
        # This helper doesn't need self or cls, so staticmethod fits.
        return marks >= 40


class Instructor(Person):
    """Another child class of Person."""

    def __init__(self, name, age, employee_id, subject):
        super().__init__(name, age)
        self.employee_id = employee_id
        self.subject = subject

    def get_role(self):
        return "Instructor"

    def show_details(self):
        print(
            f"Role: {self.get_role()} | Name: {self.name} | "
            f"Employee ID: {self.employee_id} | Subject: {self.subject}"
        )


# ============================================================
# ABSTRACTION + POLYMORPHISM
# ============================================================

class Assessment(ABC):
    """
    Every assessment must calculate a result.
    Different assessment types can calculate it differently.
    """

    @abstractmethod
    def calculate_result(self):
        pass


class Exam(Assessment):
    def __init__(self, marks_obtained, total_marks):
        self.marks_obtained = marks_obtained
        self.total_marks = total_marks

    def calculate_result(self):
        if self.total_marks <= 0:
            raise ValueError("Total marks must be greater than zero.")
        return (self.marks_obtained / self.total_marks) * 100


class Assignment(Assessment):
    def __init__(self, completed_tasks, total_tasks):
        self.completed_tasks = completed_tasks
        self.total_tasks = total_tasks

    def calculate_result(self):
        if self.total_tasks <= 0:
            raise ValueError("Total tasks must be greater than zero.")
        return (self.completed_tasks / self.total_tasks) * 100


# ============================================================
# COMPOSITION: Course HAS students
# ============================================================

class Course:
    """
    A Course contains a list of enrolled students.
    This is composition/has-a relationship:
        Course HAS Student objects.
    """

    def __init__(self, name, course_code):
        self.name = name
        self.course_code = course_code
        self.__students = []

    def add_student(self, student):
        if student not in self.__students:
            self.__students.append(student)

    def show_students(self):
        print(f"\nStudents enrolled in {self.name}:")
        if not self.__students:
            print("No students enrolled yet.")
            return

        for student in self.__students:
            print(f"- {student.name} ({student.roll_no})")

    def __len__(self):
        # Dunder/magic method: lets us use len(course).
        return len(self.__students)

    def __str__(self):
        # Dunder/magic method: controls how print(course) looks.
        return f"{self.course_code}: {self.name} ({len(self)} students)"


# ============================================================
# A SMALL DEMO OF THE FOUR PILLARS
# ============================================================

def main():
    print("=" * 60)
    print("1. ENCAPSULATION")
    print("=" * 60)

    student1 = Student("Aman", 20, "CS101", 91)
    print("Read marks using property:", student1.marks)

    # This uses the setter, so validation runs.
    student1.marks = 95
    print("Updated marks:", student1.marks)

    # Try this to see validation:
    # student1.marks = 150  # ValueError: Marks must be between 0 and 100.

    # Avoid accessing student1._Student__marks directly.
    # Name mangling is a guard against accidental access, not true security.

    print("\n" + "=" * 60)
    print("2. ABSTRACTION")
    print("=" * 60)

    # Person("Aman", 20)  # TypeError: cannot instantiate an abstract class.
    print("Person is abstract; Student and Instructor implement get_role().")

    print("\n" + "=" * 60)
    print("3. INHERITANCE")
    print("=" * 60)

    student1.introduce()  # Inherited from Person.
    student1.show_details()

    instructor1 = Instructor("Neha", 35, "TCH007", "Python")
    instructor1.introduce()
    instructor1.show_details()

    print("\n" + "=" * 60)
    print("4. POLYMORPHISM")
    print("=" * 60)

    # Same method name, different implementations:
    people = [student1, instructor1]
    for person in people:
        print(f"{person.name}'s role is {person.get_role()}")

    # Same interface calculate_result(), different calculations:
    assessments = [
        Exam(82, 100),
        Assignment(18, 20),
    ]
    for assessment in assessments:
        print(f"Assessment result: {assessment.calculate_result():.1f}%")

    print("\n" + "=" * 60)
    print("DECORATORS")
    print("=" * 60)

    course1 = Course("Object-Oriented Programming", "CS201")
    student1.enroll(course1)  # @log_call runs around enroll().
    print(course1)            # Uses __str__().
    print("Number of students:", len(course1))  # Uses __len__().
    course1.show_students()

    print("\nPass check:", Student.is_pass(student1.marks))  # @staticmethod.

    student2 = Student.from_string("Riya,19,CS102,87")
    print("Created using classmethod:")
    student2.show_details()

    print("\nTotal Student objects created:", Student.total_students)
    print("Current date/time:", datetime.now().strftime("%Y-%m-%d %H:%M"))


if __name__ == "__main__":
    main()
