"""
✅ Challenge 1:
Create an abstract User class with:

Attributes: name, email

Use protected variables

One abstract method: show_dashboard()

✅ Challenge 2:
Create a Teacher class (inherits from User) with:

Private attribute: courses (list)

Method to create_course(course_name)

Show created courses in show_dashboard()

Apply:

Encapsulation (private course list)

Inheritance from User

✅ Challenge 3:
Create a Student class (inherits from User) with:

Private attribute: enrolled_courses (list)

Method to enroll(course_name)

Show enrolled courses in show_dashboard()

Apply:

Encapsulation

Inheritance

✅ Challenge 4:
Create multiple user objects (teacher and students):

Add 2+ courses using teacher

Enroll students in different courses

✅ Challenge 5:
Loop over all users and call show_dashboard()
🔁 This will test Polymorphism — method behaves differently for each subclass

✅ Bonus Challenge (Optional):
Add exception handling in enroll() or create_course():

Prevent duplicate enrollments

Prevent empty course names

"""


from abc import ABC, abstractmethod

class User(ABC):
    def __init__(self, name, email):
        self._name = name
        self._email = email

    @abstractmethod
    def show_dashboard(self):
        print(f"Name: {self._name}\nEmail: {self._email}")


class Teacher(User):
    def __init__(self, name, email):
        super().__init__(name, email)
        self.__courses = []

    def create_course(self, course_name):
        try:
            if not course_name.strip():
                raise ValueError("Course name cannot be empty")
            if course_name in self.__courses:
                raise ValueError("Duplicate course")
            self.__courses.append(course_name)
        except ValueError as e:
            print("Error:", e)

    def show_dashboard(self):
        super().show_dashboard()
        print("Courses Created:", self.__courses, "\n")


class Student(User):
    def __init__(self, name, email):
        super().__init__(name, email)
        self.__enrolled_courses = []

    def enroll(self, course_name):
        try:
            if not course_name.strip():
                raise ValueError("Course name cannot be empty")
            if course_name in self.__enrolled_courses:
                raise ValueError("Already enrolled in this course")
            self.__enrolled_courses.append(course_name)
        except ValueError as e:
            print("Error:", e)

    def show_dashboard(self):
        super().show_dashboard()
        print("Enrolled Courses:", self.__enrolled_courses, "\n")




t = Teacher("Prof. Mehta", "mehta@college.com")
t.create_course("Python")
t.create_course("Java")
t.create_course("")  # Will raise error

s1 = Student("Kunal", "kunal@gmail.com")
s1.enroll("Python")
s1.enroll("Python")  # Will raise error

s2 = Student("Ritu", "ritu@gamil.com")
s2.enroll("Java")

obj_list = [t, s1, s2]

for obj in obj_list:
    obj.show_dashboard()
