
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
# class employee:
#     def __init__(self,empid,empname,department,basicsalary):
#         self.empid=empid
#         self.empname=empname
#         self.department=department
#         self.basicsalary=basicsalary
#     def details(self):
#         print(f"the emp id is {self.empid}")
#         print(f"the emp name is {self.empname}")
#         print(f"the emp department is {self.department}")
#         print(f"the salary of emp is {self.basicsalary}")
#     def calculate_hra(self):
#         self.hra=0.2*self.basicsalary
#         return self.hra
#     def calculate_da(self):
#         self.da=0.1*self.basicsalary
#         return self.da
#     def calculate_grosssalary(self):
#         self.grosssalary=self.basicsalary+self.hra+self.da
#         return self.grosssalary
        
# emp1=employee(2121,"usha","development",20000)
# emp1.details()
# print()
# emp2=employee(2122,"Srinivas","testing",30000)
# emp2.details()
# print()
# emp3=employee(2123,"Prasanna","management",50000)
# emp3.details()
# print(f"hra of emp1 {emp1.calculate_hra()}")
# print(emp1.calculate_da())
# print(emp1.calculate_grosssalary())
# print(f"hra of emp2 {emp2.calculate_hra()}")
# print(emp2.calculate_da())
# print(emp2.calculate_grosssalary())
# print(f"hra of emp3 {emp3.calculate_hra()}")
# print(emp3.calculate_da())
# print(emp3.calculate_grosssalary())

#3.rectangle and circle area and perimeter calculation
class Rectangle:
    def __init__(self,l,w):
        self.length=l
        self.width=w
    def AreaCalculation(self):
        return self.length*self.width
    def PerimeterCalculation(self):
        return 2*(self.length+self.width)
class Circle:
    def __init__(self,r):
        self.r=r
    def areacalculation(self):
        return 3.14*(self.r*3)
    def perimetercalculation(self):
        return 2*(3.14*self.r)
rec=Rectangle(2,3)
print(rec.AreaCalculation())
print(rec.PerimeterCalculation())
circle=Circle(5)
print(circle.areacalculation())
print(circle.perimetercalculation())

#4. Bank Account Management Using Classes and Objects 
# Question: Develop a banking application using OOPS. 
# class BankAccount:
#     def __init__(self, Account_number, Account_holder_name, Account_type, Account_balance):
#         self.Account_number = Account_number
#         self.Account_holder_name = Account_holder_name
#         self.Account_type = Account_type
#         self.Account_balance = Account_balance
#     def deposit(self, d_amount):
#         self.d_amount = d_amount
#         self.Account_balance += self.d_amount
#         print(self.Account_balance)
#     def withdraw(self, w_amount):
#         self.w_amount = w_amount
#         self.Account_balance -= self.w_amount
#         print(self.Account_balance)
#     def check_balance(self):
#         print(self.Account_balance)
#     def display_details(self):
#         print(f"After depositing the amount the account balance is {self.Account_balance}, after withdrawal the account balance is {self.Account_balance} and now the final balance present in the account is {self.Account_balance}")
# B = BankAccount(12345678, "Prasanna", "Union", 50000)
# B.deposit(10000)
# B.withdraw(5000)
# B.check_balance()
# B.display_details()

#library book management system
class Book:
    def __init__(self,bookid,booktitle,author,category,availablecopies):
        self.bookid=bookid
        self.booktitle=booktitle
        self.author=author
        self.category=category
        self.availablecopies=availablecopies
    def display_book(self):
        print(f"the Book ID is {self.bookid}")
        print(f"the Book title is {self.booktitle}")
        print(f"the Book author is {self.author}")
        print(f"the Book category is {self.category}")
        print(f"the availability of copies are{self.availablecopies}")
    def borrow_book(self):
        if self.availablecopies>0:
            self.availablecopies-=1
            print(self.availablecopies)
        else:
            print("no available copies")
    def return_book(self):
        self.availablecopies+=1
        print(self.availablecopies)
    def check_availability(self):
        if self.availablecopies>0:
            print("available")
        else:
            print("not available")

user1=Book(2323,"the narration","prasanna","love",78)
user1.display_book()
user1.borrow_book()
user1.return_book()
user1.check_availability()

#shopping product
class product:
    def __init__(self,productid,productname,category,price,availablestock):
        self.id=productid
        self.name=productname
        self.category=category
        self.price=price
        self.stock=availablestock
    def display_product(self):
        print(f"the product id is {self.id}")
        print(f"the product name is {self.name}")
        print(f"the product category is {self.category}")
        print(f"the price of the product is {self.price}")
        print(f"the available stock of {self.name} is {self.stock}")
    def update_price(self,amount):
        self.amount=amount
        self.price=self.amount
        print(self.price)
    def purchase_product(self):
        self.stock-=1
        print(self.stock)
    def add_stock(self,stockadd):
        self.stock=self.stock+self.stockadd
        print(self.stock)
    def calculate_total(self,quantity):
        print(self.price*self.quantity)
customer1=product("7878","purfume","cosmetics",900,50)
customer1.display_product()
customer1.update_price()



            

    






