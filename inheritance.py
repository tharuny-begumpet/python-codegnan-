# #single Inheritance
# class Company:
#     Company_name="Codegnan"
#     def Rules(self):
#         print("work under the company")
# class Employee(Company):
#     def work(self):
#         print("employee work")
# employee1=Employee()
# employee1.work()
# employee1.Rules()

# #Mutliple Inheritance
# class Employee1:
#     def Frontened(self):
#         print("employee1 is working on frontened project")
# class Employee2:
#     def Backend(self):
#         print("employee2 is working on backend project")

# class FinalProject(Employee1, Employee2):
#     def Production(self):
#         print("Production is Sucessfully done")

# P=FinalProject()
# P.Frontened()
# P.Backend()
# P.Production()

# #Multilevel Inheritance
# class CEO:
#     def Idea(self):
#         print("idea for work")
# class Manager(CEO):
#     def Assigning_task(self):
#         print("task assigned")
# class Employee(Manager):
#     def work(self):
#         print("employee work")
# E=Employee()
# E.Idea()
# E.Assigning_task()
# E.work()

# #Hirarchical Inheritance
# class Company:
#     def Rules(self):
#         print("follow the company rules")
# class HR(Company): #child 1
#     def Hiring(self):
#         print("Hiring the employees")
# class Development(Company): #child 2
#     def building_website(self):
#         print("building the websites")
# class sales(Company): #child 3
#     def sales(self):
#         print("sales are managed")
# hr=HR()
# dev=Development()
# sale=sales()
# hr.Rules()
# hr.Hiring()
# print()
# dev.Rules()
# dev.building_website()
# print()
# sale.Rules()
# sale.sales()

#Hybrid Inheritance
# class Student:
#     def study(self):
#         print("study time")
# class WorkingProfessional:
#     def work(self):
#         print("working employee")
# class WorkingStudent(Student,WorkingProfessional):#multiple inheritance
#     def task(self):
#         print("balancing work and study")
# class Internship(WorkingStudent):#hirarchichal inheritance
#     def internwork(self):
#         print("intern period")
# class FullTime(WorkingStudent):#hyrarchical inheritance
#     def FullWork(self):
#         print("intern converted to full time")

# intern=Internship()
# emp1=FullTime()
# intern.study()
# intern.work()
# intern.task()
# intern.internwork()
# print()
# emp1.study()
# emp1.work()
# emp1.FullWork()

#single inheritance with constructor
# class Company:
#     def  __init__(self,company_name,company_location):
#         self.company_name=company_name
#         self.company_location=company_location
#     def company_details(self):
#         print(f"the company name is {self.company_name} and its location is {self.company_location}")
#     def Rules(self):
#         print("work under the company")
# class Employee(Company):
#     def work(self):
#         print("employee work")
# employee1=Employee("Codegnan","hyderabad")
# employee1.work()
# employee1.Rules()
# employee1.company_details()

#class bank account
    #-account-holder Name
    #acount_no
    #IFSC code
#class ATM(Bank account)  
     #pin(constructor(accountholdername,account no,ifsc,pin))
     
class BankAccount:
    def AccountHolder(self):
        print()
    def AccountNo(self):
        print()
    def Code(self):
        print()
class ATM(BankAccount):
    def __init__(self,AccountHolder,AccountNo,Code,pin):
        self.AccountHolder=AccountHolder
        self.AccountNo=AccountNo
        self.Code=Code
        self.pin=pin
    def details(self):
        print(f"the account holder name is {self.AccountHolder}")
        print(f"the account number is {self.AccountNo}")
        print(f"the IFSC code is {self.Code}")
Customer1=ATM("Prasanna",7876,"ui564",2005)
Customer2=ATM("Muskan",9098,"ui87659",9008)
Customer1.details()


