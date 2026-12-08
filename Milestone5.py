class Student:
    def __init__(self, name, student_id):
        self.name = name
        self.student_id = student_id
        self.__grades = []

    def get_grades(self):
        return self.__grades[:]

    def add_grades(self, grade):
        if not isinstance(grade, (int, float)) or isinstance(grade, bool):
            raise TypeError("Grade must be a number")
        if not 0 <= grade <= 100:
            raise ValueError("Grade must be between 0 and 100")

        self.__grades.append(grade)

    def calculate_average(self):
        if not self.__grades:
            return 0
        return sum(self.__grades) / len(self.__grades)

    def calculate_grade(self):
        if not self.__grades:
            return "N/A"
        average = self.calculate_average()

        if average >= 90:
            return "A"
        elif average >= 80:
            return "B"
        elif average >= 70:
            return "C"
        elif average >= 60:
            return "D"
        else:
            return "F"

    def display_info(self):
        print("Name:", self.name)
        print("Student ID:", self.student_id)
        print("Grades:", self.get_grades())
        print("Average Grade:", round(self.calculate_average(), 2))
        print("Final Letter Grade:", self.calculate_grade())


class GraduateStudent(Student):
    def __init__(self, name, student_id, program_title):
        super().__init__(name, student_id)
        self.program_title = program_title

    def display_info(self):
        super().display_info()
        print("Program title:", self.program_title)


class UndergraduateStudent(Student):
    def __init__(self, name, student_id, major):
        super().__init__(name, student_id)
        self.major = major

    def display_info(self):
        super().display_info()
        print("Major:", self.major)


if __name__ == "__main__":
    s1 = UndergraduateStudent("Mahmoud Ahmed", "U2002", "Electrical Engineering")
    s2 = GraduateStudent("Ahmed Mohamed", "U4004", "Master Program")

    s1.add_grades(90)
    s1.add_grades(88)
    s1.add_grades(86)

    s2.add_grades(80)
    s2.add_grades(71)
    s2.add_grades(75)

    s1.display_info()
    print()
    s2.display_info()