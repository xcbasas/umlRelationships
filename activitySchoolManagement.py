from abc import ABC, abstractmethod
class Person(ABC):
    def __init__(self, name, age):
        self.name = name
        self.__age = age

    def get_name(self):
        return f"Name: {self.name}"

    def get_age(self):
        return f"Age: {self.__age}"

    @abstractmethod
    def role(self):
        return f"{self.name} is a person"

#get_age can access the private attribute __age.

class Student(Person):
    def __init__(self, name, age):
        super().__init__(name, age)

    def study(self):
        print(f"{self.name} is studying")

    def role(self):
        return f"{self.name} is a student"

class Teacher(Person):
    def __init__(self, name, age):
        super().__init__(name, age)

    def teach(self):
        print(f"{self.name} is teaching")

    def role(self):
        return f"{self.name} is a teacher"

class Principal(Person):
    def __init__(self, name, age):
        super().__init__(name,age)

    def manage_school(self):
        print(f"{self.name} is managing the school")

    def role(self):
        return f"{self.name} is the principal"

class GuidanceCounselor(Person):
    def __init__(self, name, age):
        super().__init__(name, age)

    def assist_students(self):
        print(f"{self.name} is helping the students")

    def role(self):
        return f"{self.name} is a guidance counselor"


student1 = Student("Mona", 20)
print(student1.get_name())
print(student1.get_age())
student1.study()
print(student1.role())

teacher1 = Teacher("Lina", 30)
print(f"\n{teacher1.get_name()}")
print(teacher1.get_age())
teacher1.teach()
print(teacher1.role())

principal1 = Principal("Mr. X", 55)
print(f"\n{principal1.get_name()}")
print(f"{principal1.get_age()}")
principal1.manage_school()
print(principal1.role())

counselor1 = GuidanceCounselor("Ms. Y", 40)
print(f"\n{counselor1.get_name()}")
print(f"{counselor1.get_age()}")
counselor1.assist_students()
print(counselor1.role())

person = [student1, teacher1, principal1]
for i in person:
    print(i.role())