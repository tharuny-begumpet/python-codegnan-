# class class_name:
#     def method1(class_instance):
#         print(class_instance)
#         print("method")
#     def method2(class_instance):
#         class_instance.method1()
#     def method3(class_instance,data):
#         class_instance.data=data
#         return data
# #object creation
# object_name=class_name()
# print(object_name)
# object_name.method1()
# print()
# object_name.method2()
# #print(object_name.method3())
# print(object_name.method3(10))

# class class_name:
#     def __int__(class_instance,subject,Class):
#         class_instance.subject=subject
#         class_instance.Class=Class
#     def instance_details(class_instance):
#         print(class_instance.subject,class_instance.Class)
#     def method3(class_instance,data):
#         class_instance.data=data
#         return data
# Subject=input()
# c=input()
# object_name=class_name(Subject,c)
# print(object_name.method3(10))
# object_name.instance_details()

# class class_name:
#   def __init__(class_instance,subject,Class):
#     class_instance.subject = subject
#     class_instance.Class = Class
#   def instance_details(class_instance):
#     print(class_instance.subject,class_instance.Class,class_instance.data )
#   def method3(class_instance,data):
#     class_instance.data = data
#     return data
# # driver code
# Subject = input()
# C = input()
# # object creation
# object_name = class_name(Subject,C)
# print(object_name.method3(10))
# object_name.instance_details()

#Encapsulation
# class employee:
#     def __init__(self,name,Id,project,salary):
#         self.ename=name
#         self.eID=Id         #public 
#         self._eproject=project #protect
#         self.__esalary=salary   #private
#     def emp_details(self):
#         print(self.ename,self.eID,self._eproject)
#     def emp_salary(self):
#       print(self.__esalary)
# Name=input("enter your name: ")
# Id=int(input("enter your id: "))
# Project=input("enter your project: ")
# Salary=int(input("enter your salary: "))
# #object creation
# emp1=employee(Name,Id,Project,Salary)
# emp1.emp_details()
# emp1.emp_salary()
# #print(emp1.__salary)

#polymorphism-default arguments
class A:
    def method(self,a,b,c,d=0,e=0):
        return a+b+c+d+e
o=A()
print(o.method(1,2,3))
print(o.method(1,2,3,4))
print(o.method(1,2,3,4,5))
print()
class B:
    #variable length
    def method1(self,*args):
        return sum(args)
j=B()
print(j.method1(1,2,3,4,5,6,7))
