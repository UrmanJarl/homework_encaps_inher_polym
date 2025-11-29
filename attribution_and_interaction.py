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

    def rate_lecture(self, lecturer, course, grade):
        if (isinstance(lecturer, Lecturer)
                and course in self.courses_in_progress
                and course in lecturer.courses_attached
                and 1 <= grade <= 10):
            if course in lecturer.grades:
                lecturer.grades[course] += [grade]
            else:
                lecturer.grades[course] = [grade]
        else:
            return 'Ошибка'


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
                and course in student.courses_in_progress
                and 1 <= grade <= 10):
            if course in student.grades:
                student.grades[course] += [grade]
            else:
                student.grades[course] = [grade]
        else:
            return 'Ошибка'


'''Проверка выставления оценок лекторам и студентам'''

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

student_1.rate_lecture(lecturer_1, 'Python', 6)
student_2.rate_lecture(lecturer_1, 'C++', 9)
student_2.rate_lecture(lecturer_1, 'Python', 9)  # not count
student_1.rate_lecture(lecturer_2, 'Python', 10)
student_1.rate_lecture(lecturer_2, 'Java', 7)  # not count
student_2.rate_lecture(lecturer_2, 'Kotlin', 6)

print(student_1.grades)  # {'Python': [4, 5], 'Java': [8, 7]}
print(student_2.grades)  # {'C++': [8], 'Kotlin': [7]}
print(lecturer_1.grades)  # {'Python': [6], 'C++': [9]}
print(lecturer_2.grades)  # {'Python': [10], 'Kotlin': [6]}

print(student_1.rate_lecture(lecturer_1, 'Python', 15))  # Ошибка
print(student_1.rate_lecture(lecturer_1, 'C++', 8))  # Ошибка
print(reviewer_1.rate_student(student_1, 'Python', 15))  # Ошибка
print(reviewer_1.rate_student(student_1, 'C++', 8))  # Ошибка