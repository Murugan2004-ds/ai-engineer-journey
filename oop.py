class Student:
    def __init__(self,name,marks):
        self.name =name
        self.marks =marks

    def is_pass(self):
        return self.marks >=50

    def grade(self):
        if  self.marks >=75:
            return "Distinction"
        elif self.marks >=50:
            return "pass"
        else:
            return "Fail"
              

s1 = Student("Murugan",72)
s2 = Student("Ravi",40)

print(s1.name,s1.is_pass(),s1.grade())
print(s2.name,s2.is_pass(),s2.grade())