# Inheritance allows you to create specialized types of classes and objects, and share behavior across instances.
# Inheriting from a class
class Person:
    def __init__(self, name):
        self.name = name
    def say_hello(self):
        print('Hello, ' + self.name)

class Student(Person):
    def __init__(self, name, school):
        super().__init__(name)
        self.school = school
    
    def sing_school_song(self):
        print('Ode to ' + self.school)
    def say_hello(self):
        # Let the parent do some work
        return super().say_hello()
        # Add on custom code
        print("I am a  Billionaire")
    def __str__(self):
        return f'{self.name} attends {self.school}'

student = Student('Aashu Chhantyal', 'UMD')
student.say_hello()
student.sing_school_song()
print(student)

# What are you?
print(f'Is this a student? {isinstance(student, Student)}')
print(f'Is this a person? {isinstance(student, Person)}')
print(f'Is student a Person? {issubclass(Student, Person)}')