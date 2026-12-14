
# class Students:
#     def __init__(self,stuid,stuname,age,course,collegename):
#         self.stuid=stuid
#         self.stuname=stuname
#         self.age=age
#         self.course=course
#         self.collegename=collegename
#     def details(self):
#         print(f"the Student id is {self.stuid}")
#         print(f"the Student name is {self.stuname}")
#         print(f"the age of student is {self.age}")
#         print(f"the course of student is {self.course}")
#         print(f"the colleganame of student is {self.collegename}")
# Student1=Students(2121,"usha",17,"cs","bvrit")
# Student1.details()
# print()
# Student2=Students(2122,"Srinivas",14,"cs","vvism")
# Student2.details()
# print()
# Student3=Students(2123,"Prasanna",21,"cs","vvism")
# Student3.details()
# print(Student1.stuname)
# Student2.course="Maths"
# print(Student2.course)
# Student2.details()

#Develop an employee management application using classes and objects. 
class employee:
    def __init__(self,empid,empname,department,basicsalary):
        self.empid=empid
        self.empname=empname
        self.department=department
        self.basicsalary=basicsalary
    def details(self):
        print(f"the emp id is {self.empid}")
        print(f"the emp name is {self.empname}")
        print(f"the emp department is {self.department}")
        print(f"the salary of emp is {self.basicsalary}")
    def calculate_hra(self):
        self.hra=0.2*self.basicsalary
        return self.hra
    def calculate_da(self):
        self.da=0.1*self.basicsalary
        return self.da
    def calculate_grosssalary(self):
        self.grosssalary=self.basicsalary+self.hra+self.da
        return self.grosssalary
        
emp1=employee(2121,"usha","development",20000)
emp1.details()
print()
emp2=employee(2122,"Srinivas","testing",30000)
emp2.details()
print()
emp3=employee(2123,"Prasanna","management",50000)
emp3.details()
print(f"hra of emp1 {emp1.calculate_hra()}")
print(emp1.calculate_da())
print(emp1.calculate_grosssalary())
print(f"hra of emp2 {emp2.calculate_hra()}")
print(emp2.calculate_da())
print(emp2.calculate_grosssalary())
print(f"hra of emp3 {emp3.calculate_hra()}")
print(emp3.calculate_da())
print(emp3.calculate_grosssalary())
