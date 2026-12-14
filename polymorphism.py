# class Google:
#     def employee1(self):
#         print("google employee1")
# class Accenture():
#     def employee1(self):
#         print("accenture employee1 ")
# E1=Accenture()
# e1=Google()
# e1.employee1()
# E1.employee1()

# #method overriding
# class Google:
#     def employee1():
#         print("google employee1")
# class Accenture(Google):
#     def employee1(self):
#         print("accenture employee1 ")
# E1=Accenture()
# E1.employee1()
# Google.employee1()

# #method overriding(another approach(super method))
# class Google:
#     def employee1(self):
#         print("google employee1")
# class Accenture(Google):
#     def employee1(self):
#         super().employee1() 
#         print("accenture employee1 ")
# E1=Accenture()
# E1.employee1()

# #python doesn't allow traditional method over loading
# def add1(a,b):
#     return a+b
# def add1(a,b,c):
#     return a+b+c
# def add1(a,b,c,d):#only this would be conisidered 
#     return a+b+c+d
# sum1=add1(10,20,30,40)
# print(sum1)
# #add1(1,2) and add1(1,2,3)-can not be handled

# #method overloading-default arguments
# def add2(a,b,c=0,d=0):
#     return a+b+c+d
# print(add2(10,20))
# print(add2(10,20,30))
# print(add2(10,20,30,40))

# #method overloading-variable length arguments
# def add3(*a):
#     return sum(a)
# print(add3(10,20))
# print(add3(10,20,30))
# print(add3(10,20,30,40))
# print(add3(10,20,30,40,50,60))

# #operator Overloading
# # + ---> __add__() (addition of two interger,float,string,list,tuple)
# #- ---> __sub__() (subtraction of two integers,float,set operations)
# a=10
# b=20
# print(a+b)
# list1=[10,20]
# list2=[3,4,5]
# print(list1+list2)
# str1="python"
# str2="coding"
# print(str1+str2)

# class Google:
#     def employee1(self):
#         print("google employee1")
# class Accenture:
#     def employee1(self):
#         print("accenture employee1 ")
# list_employee=[Google(),Accenture()]
# for e in list_employee:
#     e.employee()




#calculating interest for different banks
class details:
     def __init__(self,p,r,t):
             self.p=p
             self.r=r
             self.t=t
class HDFC(details):
    def interest(self):
        print((self.p*self.r*self.t)/100)
class SBI(details):
    def interest(self):
            print((self.p*self.r*self.t)/100)   

list_bank=[HDFC(20000,2,2),SBI(10000,2,2)]
for e in list_bank:
    e.interest()

# Area calculator - (calculate_area()) - triangle, square, rectangle, rhombus
class Triangle:
    def _init_(self, b, h):
        self.b = b
        self.h = h
    def calculate_area(self):
        print(1/2 * self.b * self.h)

class Square:
    def _init_(self, s):
        self.s = s
    def calculate_area(self):
        print(self.s * self.s)

class Rectangle:
    def _init_(self, l, w):
        self.l = l
        self.w = w
    def calculate_area(self):
         print(self.l * self.w)

class Rhombus:
    def _init_(self, d1, d2):
          self.d1 = d1
          self.d2 = d2
    def calculate_area(self):
         print(1/2 * self.d1 * self.d2)

area_calculator = [Triangle(10, 5), Square(4), Rectangle(10, 5), Rhombus(8, 6)]
for e in area_calculator:
     e.calculate_area()

#payment gateway
'''class PhonePay:
    def make_payment(self):
        print("Money received on PhonePay")

class GPay:
    def make_payment(self):
        print("Money received on GPay")

class PayTM:
    def make_payment(self):
        print("Money received on PayTM")

class NetBanking:
    def make_payment(self):
        print("Money received on NetBanking")

Payment_gateway = [PhonePay(), GPay(), PayTM(), NetBanking()]
for e in Payment_gateway:
    e.make_payment()'''

# Notification system - (send_notification()) - amazon, meesho, flipcart, myntra
'''class Amazon:
    def send_notification(self):
        print("Your Amazon product was delivered")

class Meesho:
    def send_notification(self):
        print("Your Meesho product was delivered")

class Flipcart:
    def send_notification(self):
        print("Your Flipcart product was delivered")

class Myntra:
    def send_notification(self):
        print("Your Myntra product was delivered")

Notification_system = [Amazon(), Meesho(), Flipcart(), Myntra()]
for e in Notification_system:
    e.send_notification()'''