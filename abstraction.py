# from abc import ABC,abstractmethod
# class shape(ABC):
#     @abstractmethod 
#     def area_calculation(self):
#         pass
#     @abstractmethod
#     def perimeter_calculation(self):
#         pass
# class Rectangle(shape):
#     def __init__(self,l,b):
#         self.length=l
#         self.width=b
#     def area_calculation(self):
#         return self.length*self.width
#     def perimeter_calculation(self):
#         return 2*(self.length+self.width)
# class square(shape):
#     def __init__(self,s):
#         self.side=s
#     def area_calculation(self):
#         return self.side**2
#     def perimeter_calculation(self):
#         return 4*(self.side)
# # list_area=[Rectangle(2,5),square(10)]
# # for i in list_area:
# #     i.area_calculation()

# r=Rectangle(2,6)
# areaR=r.area_calculation()
# perimeterR=r.perimeter_calculation()
# print(f"the area of rectangle is {areaR} and perimeter of rectangle is {perimeterR}")
# s=square(10)
# areaS=s.area_calculation()
# perimeterS=s.perimeter_calculation()
# print(f"the area of square is {areaS} and perimeter of square is {perimeterS}")


from abc import ABC,abstractmethod
class shape(ABC):
    @abstractmethod 
    def area_calculation(self):
        pass
    @abstractmethod
    def perimeter_calculation(self):
        pass
class Rectangle(shape):
    def __init__(self,l,b):
        self.length=l
        self.width=b
    def area_calculation(self):
        print(self.length*self.width)
    def perimeter_calculation(self):
        print(2*(self.length+self.width))
class square(shape):
    def __init__(self,s):
        self.side=s
    def area_calculation(self):
        print(self.side**2)
    def perimeter_calculation(self):
        print(4*(self.side))
list_area=[Rectangle(2,5),square(10)]
for i in list_area:
    i.area_calculation()
for i in list_area:
    i.perimeter_calculation()

# r=Rectangle(2,6)
# areaR=r.area_calculation()
# perimeterR=r.perimeter_calculation()
# print(f"the area of rectangle is {areaR} and perimeter of rectangle is {perimeterR}")
# s=square(10)
# areaS=s.area_calculation()
# perimeterS=s.perimeter_calculation()
# print(f"the area of square is {areaS} and perimeter of square is {perimeterS}")

# social media
# abstractmethods
#  - msgs, calls, status, settings
# unique
# whatsapp - contacts, payment, communities
# instagram - reels, posts, followers

from abc import ABC, abstractmethod
class Socialmedia(ABC):
    @abstractmethod
    def messages(self):
        pass
    @abstractmethod
    def calls(self):
        pass 
    @abstractmethod
    def status(self):
        pass
    @abstractmethod
    def settings(self):
        pass
class WhatsApp(Socialmedia):
    def messages(self):
        return "Messages are sent in WhatsApp"
    def calls(self):
        return "Calls can be possible in WhatsApp"
    def status(Self):
        return "Status is available in WhatsApp"
    def settings(self):
        return "There is settings option in WhatsApp"
    def contacts(self):
        return "Contacts is only available in WhatsApp"
    def payment(self):
        return "Payment is done by WhatsApp"
    def communities(self):
        return "Communities are in WhatsApp"
class InstaGram(Socialmedia):
    def messages(self):
        return "Messages are sent in InstaGram"
    def calls(self):
        return "Calls can be possible in InstaGram"
    def status(self):
        return "Status is available in InstaGram"
    def settings(self):
        return "There is settings option in InstaGram"
    def reels(self):
        return "Reels are available in InstaGram"
    def posts(self):
        return "We can post in InstaGram"
    def followers(self):
        return "Followers are seen in InstaGram"
W = WhatsApp()
print(W.messages())
print(W.calls())
print(W.status())
print(W.settings())
print(W.contacts())
print(W.payment())
print(W.communities())
print()
I = InstaGram()
print(I.messages())
print(I.calls())
print(I.status())
print(I.settings())
print(I.reels())
print(I.posts())
print(I.followers())