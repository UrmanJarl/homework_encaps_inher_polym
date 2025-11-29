class Student:
    students_list = []
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}
        Student.students_list.append(self)

    def __del__(self):
        Student.students_list.remove(self)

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

    def average_grade(self):
        average_list = []
        # count = 0
        for course, grade in self.grades.items():
            average_list += grade
        if len(average_list) != 0:
            self.average_grade = sum(average_list) / len(average_list)
            return f'{self.average_grade}'
        else:
            self.average_grade = 0
            return f'{self.average_grade}'

    def __str__(self):
        return (f'Имя: {self.name}\nФамилия: {self.surname}\n'
                f'Средняя оценка за домашние задания: {self.average_grade()}\n'
                f'Курсы в процессе изучения: {', '.join(self.courses_in_progress)}\n'
                f'Завершённые курсы: {', '.join(self.finished_courses)}')

    def __eq__(self, other):
        if isinstance(other, Student):
            if self.average_grade == other.average_grade:
                return f'Оценки студента {self.name} {self.surname} равны оценкам студента {other.name} {other.surname}'
            else:
                return self < other
        else:
            return 'Ошибка'

    def __lt__(self, other):
        if isinstance(other, Student):
            if self.average_grade < other.average_grade:
                return f'Оценки студента {self.name} {self.surname} ниже, чем студента {other.name} {other.surname}'
            elif self.average_grade > other.average_grade:
                return f'Оценки студента {self.name} {self.surname} выше, чем студента {other.name} {other.surname}'
            else:
                return f'Оценки студента {self.name} {self.surname} равны оценкам студента {other.name} {other.surname}'
        else:
            return 'Ошибка'

    def __le__(self, other):
        if isinstance(other, Student):
            if self.average_grade <= other.average_grade:
                return f'Оценки студента {self.name} {self.surname} не выше, чем студента {other.name} {other.surname}'
            else:
                return f'Оценки студента {self.name} {self.surname} выше, чем студента {other.name} {other.surname}'
        else:
            return 'Ошибка'

    def __ge__(self, other):
        if isinstance(other, Student):
            if self.average_grade >= other.average_grade:
                return f'Оценки студента {self.name} {self.surname} не ниже, чем студента {other.name} {other.surname}'
            else:
                return f'Оценки студента {self.name} {self.surname} ниже, чем студента {other.name} {other.surname}'
        else:
            return 'Ошибка'


class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []


class Lecturer(Mentor):
    lecturers_list = []
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}
        Lecturer.lecturers_list.append(self)

    def __del__(self):
        Lecturer.lecturers_list.remove(self)

    def average_grade(self):
        average_list = []
        for course, grade in self.grades.items():
            average_list += grade
        if len(average_list) != 0:
            self.average_grade = sum(average_list) / len(average_list)
            return f'{self.average_grade}'
        else:
            self.average_grade = 0
            return f'{self.average_grade}'

    def __str__(self):
        return (f'Имя: {self.name}\nФамилия: {self.surname}\n'
                f'Средняя оценка за лекции: {self.average_grade()}')

    def __eq__(self, other):
        if isinstance(other, Lecturer):
            if self.average_grade == other.average_grade:
                return f'Оценки лектора {self.name} {self.surname} равны оценкам лектора {other.name} {other.surname}'
            else:
                return self < other
        else:
            return 'Ошибка'

    def __lt__(self, other):
        if isinstance(other, Lecturer):
            if self.average_grade < other.average_grade:
                return f'Оценки лектора {self.name} {self.surname} ниже, чем лектора {other.name} {other.surname}'
            elif self.average_grade > other.average_grade:
                return f'Оценки лектора {self.name} {self.surname} выше, чем лектора {other.name} {other.surname}'
            else:
                return f'Оценки лектора {self.name} {self.surname} равны оценкам лектора {other.name} {other.surname}'
        else:
            return 'Ошибка'

    def __le__(self, other):
        if isinstance(other, Lecturer):
            if self.average_grade <= other.average_grade:
                return f'Оценки лектора {self.name} {self.surname} не выше, чем лектора {other.name} {other.surname}'
            else:
                return f'Оценки лектора {self.name} {self.surname} выше, чем лектора {other.name} {other.surname}'
        else:
            return 'Ошибка'

    def __ge__(self, other):
        if isinstance(other, Lecturer):
            if self.average_grade >= other.average_grade:
                return f'Оценки лектора {self.name} {self.surname} не ниже, чем лектора {other.name} {other.surname}'
            else:
                return f'Оценки лектора {self.name} {self.surname} ниже, чем лектора {other.name} {other.surname}'
        else:
            return 'Ошибка'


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

    def __str__(self):
        return (f'Имя: {self.name}\nФамилия: {self.surname}')


def average_grade_all_students(students, course):
    student_average_list = []
    for student in students:
        if course in student.grades:
            student_average_list += student.grades[course]
        else:
            pass
    if len(student_average_list) != 0:
        return f'Средняя оценка всех студентов по курсу {course}: {sum(student_average_list) / len(student_average_list)}'
    else:
        return f'Нет оценок за домашние задания по курсу {course}'

def average_grade_all_lecturers(lecturers, course):
    lecturer_average_list = []
    for lecturer in lecturers:
        if course in lecturer.grades:
            lecturer_average_list += lecturer.grades[course]
        else:
            pass
    if len(lecturer_average_list) != 0:
        return f'Средняя оценка всех лекторов по курсу {course}: {sum(lecturer_average_list) / len(lecturer_average_list)}'
    else:
        return f'Нет оценок за лекции по курсу {course}'


'''Полевые испытания'''

student_1 = Student('Анна', 'Иванова', 'Ж')
student_2 = Student('Иван', 'Петров', 'М')
reviewer_1 = Reviewer('Ольга', 'Петрова')
reviewer_2 = Reviewer('Алексей', 'Иванов')
lecturer_1 = Lecturer('Александр', 'Сидоров')
lecturer_2 = Lecturer('Мария', 'Смирнова')

student_1.courses_in_progress += ['Python', 'Java']
student_2.courses_in_progress += ['C++', 'Kotlin']
student_1.add_courses('Введение в программирование')
student_2.add_courses('История компьютера')
reviewer_1.courses_attached += ['Python', 'Java', 'C++']
reviewer_2.courses_attached += ['Python', 'Java', 'Kotlin']
lecturer_1.courses_attached += ['Python', 'Java', 'C++']
lecturer_2.courses_attached += ['C++', 'Kotlin', 'Python']

reviewer_1.rate_student(student_1, 'Python', 4)
reviewer_1.rate_student(student_1, 'Java', 8)
reviewer_2.rate_student(student_1, 'Python', 5)
reviewer_2.rate_student(student_1, 'Java', 7)
reviewer_1.rate_student(student_2, 'C++', 8)
reviewer_1.rate_student(student_2, 'Kotlin', 6)  # not count
reviewer_2.rate_student(student_2, 'Kotlin', 7)
reviewer_2.rate_student(student_2, 'Python', 5)  # not count

student_1.rate_lecture(lecturer_1, 'Python', 6)
student_2.rate_lecture(lecturer_1, 'C++', 9)
student_2.rate_lecture(lecturer_1, 'Python', 9)  # not count
student_1.rate_lecture(lecturer_2, 'Python', 10)
student_1.rate_lecture(lecturer_2, 'Java', 7)  # not count
student_2.rate_lecture(lecturer_2, 'Kotlin', 6)


print(isinstance(student_1, Student))  # True
print(isinstance(lecturer_1, Lecturer))  # True
print(isinstance(lecturer_1, Reviewer))  # False
print(isinstance(reviewer_1, Reviewer))  # True
print()

print(student_1.grades)  # {'Python': [4, 5], 'Java': [8, 7]}
print(student_2.grades)  # {'C++': [8], 'Kotlin': [7]}
print(lecturer_1.grades)  # {'Python': [6], 'C++': [9]}
print(lecturer_2.grades)  # {'Python': [10], 'Kotlin': [6]}
print()

print(student_1.rate_lecture(lecturer_1, 'Python', 15))  # Ошибка
print(student_1.rate_lecture(lecturer_1, 'C++', 8))  # Ошибка
print(reviewer_1.rate_student(student_1, 'Python', 15))  # Ошибка
print(reviewer_1.rate_student(student_1, 'C++', 8))  # Ошибка
print()

print(student_1)
print()
print(student_2)
print()

print(student_1 == student_2)  # 1 ниже 2
print(student_1 > student_2)  # 2 выше 1
print(student_2 <= student_1)  # 2 выше 1
print(student_2 == student_1)  # 2 выше 1
print(student_1 == lecturer_1)  # Ошибка
print()

print(lecturer_1)
print()
print(lecturer_2)
print()

print(lecturer_1 == lecturer_2)  # 1 ниже 2
print(lecturer_2 == lecturer_1)  # 2 выше 1
print(lecturer_1 < lecturer_2)  # 1 ниже 2
print(lecturer_1 <= lecturer_2)  # 1 не выше 2
print(lecturer_2 >= lecturer_1)  # 2 не ниже 1
print(lecturer_1 < student_1)  # Ошибка
print()

print(reviewer_1)
print()
print(reviewer_2)
print()

print(average_grade_all_students(Student.students_list, 'Python'))  # 4.5
print(average_grade_all_students(Student.students_list, 'Java'))  # 7.5
print(average_grade_all_students(Student.students_list, 'Kotlin'))  # 7.0
print(average_grade_all_students(Student.students_list, 'C++'))  # 8.0
print()

print(average_grade_all_lecturers(Lecturer.lecturers_list, 'Python'))  # 8.0
print(average_grade_all_lecturers(Lecturer.lecturers_list, 'Java'))  # Нет оценок
print(average_grade_all_lecturers(Lecturer.lecturers_list, 'Kotlin'))  # 6.0
print(average_grade_all_lecturers(Lecturer.lecturers_list, 'C++'))  # 9.0