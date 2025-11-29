class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def add_courses(self, course_name):
        self.finished_courses.append(course_name)


class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []


class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}


class Reviewer(Mentor):
    def rate_student(self, student, course, grade):
        if (isinstance(student, Student)
                and course in self.courses_attached
                and course in student.courses_in_progress):
            if course in student.grades:
                student.grades[course] += [grade]
            else:
                student.grades[course] = [grade]
        else:
            return 'Ошибка'

'''Проверка работы новых классов'''
student_1 = Student('Анна', 'Иванова', 'Ж')
student_2 = Student('Иван', 'Петров', 'М')
reviewer_1 = Reviewer('Ольга', 'Петрова')
reviewer_2 = Reviewer('Алексей', 'Иванов')
lecturer_1 = Lecturer('Александр', 'Сидоров')
lecturer_2 = Lecturer('Мария', 'Смирнова')

student_1.courses_in_progress += ['Python', 'Java']
student_2.courses_in_progress += ['C++', 'Kotlin']
reviewer_1.courses_attached += ['Python', 'Java', 'C++']
reviewer_2.courses_attached += ['Python', 'Java', 'Kotlin']
lecturer_1.courses_attached += ['Python', 'Java', 'C++']
lecturer_2.courses_attached += ['C++', 'Kotlin', 'Python']

reviewer_1.rate_student(student_1, 'Python', 4)
reviewer_1.rate_student(student_1, 'Java', 8)
reviewer_2.rate_student(student_1, 'Python', 5)
reviewer_2.rate_student(student_1, 'Java', 7)
reviewer_1.rate_student(student_2, 'C++', 8)
reviewer_1.rate_student(student_2, 'Kotlin', 7)  # not count
reviewer_2.rate_student(student_2, 'Kotlin', 7)
reviewer_2.rate_student(student_2, 'Python', 5)  # not count

print(isinstance(student_1, Student))  # True
print(isinstance(lecturer_1, Lecturer))  # True
print(isinstance(lecturer_1, Reviewer))  # False
print(isinstance(reviewer_1, Reviewer))  # True