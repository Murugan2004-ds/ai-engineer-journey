class Person:
    def __init__(self,name):
        self.name = name
    def intro(self):
        return "I am " + self.name

class Student(Person):
    def __init__(self,name,course):
        super().__init__(name)
        self.course = course

    def intro(self):
        return super().intro() + ", studying " + self.course

class Teacher(Person):
    def __init__(self,name,subject):
        super().__init__(name)
        self.subject =subject

    def intro(self):
        return f"{super().intro()}, {self.subject} teacher"       

p = Person("Murugan")
s = Student("Murugan","AI") 
t = Teacher("Murugan","AI Engineering")

print(p.intro())
print(s.intro())
print(t.intro())

