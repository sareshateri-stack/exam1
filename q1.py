class Student:

    def __init__(self, name, student_id):
        self.name = name
        self.student_id = student_id
        self.grades = []

    def add_grade(self, grade):
        if 0 <= grade <= 20:
            self.grades.append(grade)
        else:
            print("Grade must be between 0 and 20.")

    def calculate_average(self):
        if len(self.grades) == 0:
            return None

        return sum(self.grades) / len(self.grades)

    def __str__(self):
        average = self.calculate_average()

        if average is None:
            return f"Name: {self.name}, ID: {self.student_id}, No grades available."

        return f"Name: {self.name}, ID: {self.student_id}, Average: {average:.2f}"

    def __eq__(self, other):
        if not isinstance(other, Student):
            return False

        average1 = self.calculate_average()
        average2 = other.calculate_average()

        if average1 is None or average2 is None:
            return False

        return average1 == average2


def main():

    student1 = Student("Ali", 101)
    student2 = Student("Reza", 102)

    student1.add_grade(18)
    student1.add_grade(16)
    student1.add_grade(20)

    student2.add_grade(15)
    student2.add_grade(19)
    student2.add_grade(20)

    print(student1)
    print(student2)

    if student1 == student2:
        print("Both students have the same average.")
    else:
        print("Students have different averages.")


if __name__ == "__main__":
    main()
