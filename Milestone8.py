
class Student:
    def __init__(self, name, student_id):
        self.name = name
        self.student_id = student_id
        self.__grades = []

    def get_grades(self):
        return self.__grades[:]

    def add_grades(self, grade):
        if 0 <= grade <= 100:
            self.__grades.append(grade)
        else:
            print("Invalid grade:", grade, "- must be between 0 and 100")

    def calculate_average(self):
        if len(self.__grades) == 0:
            return 0
        return sum(self.__grades) / len(self.__grades)

    def calculate_grade(self):
        if len(self.__grades) == 0:
            return "N/A"
        avg = self.calculate_average()
        if avg >= 70:
            return "A"
        elif avg >= 60:
            return "B"
        elif avg >= 50:
            return "C"
        elif avg >= 40:
            return "D"
        else:
            return "F"

    def display_info(self):
        print("Name:", self.name)
        print("ID:", self.student_id)
        print("Grades:", self.get_grades())
        print("Average:", round(self.calculate_average(), 2))
        print("Letter Grade:", self.calculate_grade())


class UndergraduateStudent(Student):
    def __init__(self, name, student_id, major):
        super().__init__(name, student_id)
        self.major = major

    def display_info(self):
        print("--- Undergraduate Student ---")
        super().display_info()
        print("Major:", self.major)


class GraduateStudent(Student):
    def __init__(self, name, student_id, program_title):
        super().__init__(name, student_id)
        self.program_title = program_title

    def display_info(self):
        print("--- Graduate Student ---")
        super().display_info()
        print("Program:", self.program_title)


def grades_sort(students):
    sorted_list = students[:]
    n = len(sorted_list)
    for i in range(n - 1):
        min_index = i
        for j in range(i + 1, n):
            if sorted_list[j].calculate_average() < sorted_list[min_index].calculate_average():
                min_index = j
        if min_index != i:
            sorted_list[i], sorted_list[min_index] = sorted_list[min_index], sorted_list[i]
    return sorted_list


def save_students(students, filename="students.txt"):
    try:
        with open(filename, "w") as file:
            for student in students:
                if isinstance(student, UndergraduateStudent):
                    student_type = "Undergraduate"
                    extra = student.major
                elif isinstance(student, GraduateStudent):
                    student_type = "Graduate"
                    extra = student.program_title
                elif isinstance(student, Student):
                    student_type = "Student"
                    extra = ""
                else:
                    print("Skipping invalid student object.")
                    continue

                grades = ";".join(str(grade) for grade in student.get_grades())
                file.write(f"{student_type},{student.name},{student.student_id},{extra},{grades}\n")

        print("Students saved successfully.")
    except OSError as error:
        print("Error saving students:", error)


def read_students(filename="students.txt"):
    students = []

    try:
        with open(filename, "r") as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue

                data = line.split(",")
                if len(data) != 5:
                    print("Skipping invalid line:", line)
                    continue

                student_type, name, student_id, extra, grades = data

                if student_type == "Undergraduate":
                    student = UndergraduateStudent(name, student_id, extra)
                elif student_type == "Graduate":
                    student = GraduateStudent(name, student_id, extra)
                elif student_type == "Student":
                    student = Student(name, student_id)
                else:
                    print("Skipping unknown student type:", student_type)
                    continue

                for grade in grades.split(";"):
                    if not grade:
                        continue
                    try:
                        student.add_grades(float(grade))
                    except ValueError:
                        print("Skipping invalid grade:", grade)

                students.append(student)

    except FileNotFoundError:
        print("File not found:", filename)

    return students


def main():
    s1 = UndergraduateStudent("Mahmoud Ahmed", "U2002", "Electrical Engineering")
    s2 = GraduateStudent("Ahmed Mohamed", "U4004", "Master Program")
    s3 = UndergraduateStudent("Omar Ali", "U1001", "Electrical Engineering")
    students = [s1, s2, s3]

    all_grades = [[90, 88, 86], [80, 71, 75], [74, 92, 82]]
    for student, grades in zip(students, all_grades):
        for grade in grades:
            student.add_grades(grade)

    for student in students:
        student.display_info()
        print()

    print("Sorted by average (lowest first):")
    for student in grades_sort(students):
        print(student.name, round(student.calculate_average(), 2))
    print()

    save_students(students)
    print("Loaded", len(read_students()), "students from the file.")
    read_students("missing.txt")
    
import os
import tempfile
import unittest

class TestMilestone8(unittest.TestCase):

    def test_valid_grades_average(self):
        student = Student("Ahmed", "101")
        student.add_grades(70)
        student.add_grades(80)
        student.add_grades(90)
        self.assertEqual(student.get_grades(), [70, 80, 90])
        self.assertEqual(student.calculate_average(), 80)

    def test_invalid_grades(self):
        student = Student("Mahmoud", "102")
        student.add_grades(-1)
        student.add_grades(101)
        self.assertEqual(student.get_grades(), [])

    def test_grade_ranges(self):
        student = Student("Ali", "103")
        student.add_grades(0)
        student.add_grades(100)
        self.assertEqual(student.get_grades(), [0, 100])
        self.assertEqual(student.calculate_average(), 50)

    def test_empty_grades(self):
        student = Student("Mohamed", "104")
        self.assertEqual(student.get_grades(), [])
        self.assertEqual(student.calculate_average(), 0)
        self.assertEqual(student.calculate_grade(), "N/A")

    def test_read_students(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            filename = os.path.join(temp_dir, "students.txt")
            students = [
                UndergraduateStudent("Ahmed", "101", "EEE"),
                GraduateStudent("Mahmoud", "102", "Master"),
            ]
            students[0].add_grades(80)
            students[0].add_grades(90)
            students[1].add_grades(85)
            students[1].add_grades(95)

            save_students(students, filename)
            loaded_students = read_students(filename)

            self.assertEqual(len(loaded_students), 2)

            self.assertIsInstance(loaded_students[0], UndergraduateStudent)
            self.assertEqual(loaded_students[0].name, "Ahmed")
            self.assertEqual(loaded_students[0].student_id, "101")
            self.assertEqual(loaded_students[0].major, "EEE")
            self.assertEqual(loaded_students[0].get_grades(), [80.0, 90.0])

            self.assertIsInstance(loaded_students[1], GraduateStudent)
            self.assertEqual(loaded_students[1].name, "Mahmoud")
            self.assertEqual(loaded_students[1].student_id, "102")
            self.assertEqual(loaded_students[1].program_title, "Master")
            self.assertEqual(loaded_students[1].get_grades(), [85.0, 95.0])

    def test_missing_file(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            filename = os.path.join(temp_dir, "missing.txt")
            loaded_students = read_students(filename)
            self.assertEqual(loaded_students, [])


if __name__ == "__main__":
    main()
    unittest.main()